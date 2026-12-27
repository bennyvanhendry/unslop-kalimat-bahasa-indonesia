import json
import re
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from scripts import kemas, sinkron

AKAR = kemas.AKAR
KHUSUS = sorted(AKAR.glob("skills/*/SKILL.md"))
WAJIB = {"UKBI-" + s for s in ("artikel", "berita", "ui", "panduan", "vo", "video", "promosi", "analisis")}


class Skill(unittest.TestCase):
    def test_pilihan_utama_sama_dengan_skill_yang_tersedia(self):
        utama = (AKAR / "SKILL.md").read_text(encoding="utf-8")
        rute = re.findall(r"\[(UKBI-[a-z-]+)\]\((skills/[^)]+)\)", utama)
        self.assertTrue(WAJIB <= {s.parent.name for s in KHUSUS})
        self.assertCountEqual(rute, [(s.parent.name, s.relative_to(AKAR).as_posix()) for s in KHUSUS])
        manifest = json.loads((AKAR / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertCountEqual(manifest["plugins"][0]["skills"], ["./", "./skills/"])

    def test_nama_dan_pemanggilan(self):
        for berkas in [AKAR / "SKILL.md"] + KHUSUS:
            nama = "UKBI" if berkas.parent == AKAR else berkas.parent.name
            with self.subTest(nama=nama):
                self.assertRegex(nama, r"^UKBI(?:-[a-z0-9]+)*$")
                isi = berkas.read_text(encoding="utf-8")
                self.assertTrue(isi.startswith(f"---\nname: {nama}\ndescription:"))
                ui = (berkas.parent / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn(f'display_name: "{nama}"', ui)
                self.assertIn(f"${nama} ", ui)

    def test_konteks_utuh_saat_dipanggil_langsung(self):
        panduan = sinkron.konteks()
        for berkas in KHUSUS:
            with self.subTest(nama=berkas.parent.name):
                isi = berkas.read_text(encoding="utf-8")
                self.assertEqual(isi.count(panduan), 1)
                self.assertEqual(isi, sinkron.gabungkan(isi, panduan))

    def test_perbarui_konteks_tidak_menimpa_isi_khusus(self):
        for berkas in KHUSUS:
            isi = berkas.read_text(encoding="utf-8")
            baru = sinkron.gabungkan(isi, sinkron.JUDUL + "\nVersi untuk uji.")
            self.assertEqual(isi, sinkron.gabungkan(baru, sinkron.konteks()))


class Rilis(unittest.TestCase):
    def setUp(self):
        tempat = tempfile.TemporaryDirectory()
        self.addCleanup(tempat.cleanup)
        self.tujuan = Path(tempat.name) / "paket"

    def test_skill_tunggal(self):
        kemas.buat_zip(self.tujuan)
        with ZipFile(self.tujuan) as z:
            self.assertEqual([s for s in z.namelist() if s.endswith("/SKILL.md")], ["ukbi/SKILL.md"])
            isi = z.read("ukbi/SKILL.md").decode()
            self.assertIn("name: ukbi\n", isi)
            self.assertNotIn("](skills/", isi)
            for tautan in re.findall(r"\]\(([^)]+\.md)\)", isi):
                self.assertIn("ukbi/" + tautan, z.namelist())
            for nama, badan in kemas.khusus():
                self.assertEqual(z.read(f"ukbi/references/{nama}.md").decode(), badan)
            self.assertIn("ukbi/data/README.md", z.namelist())

    def test_plugin_memuat_skill_utama_dan_semua_subskill(self):
        kemas.buat_plugin(self.tujuan)
        with ZipFile(self.tujuan) as z:
            plugin = json.loads(z.read(".claude-plugin/plugin.json"))
            self.assertIn(".", plugin["skills"])
            toko = json.loads((AKAR / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
            self.assertEqual(plugin["version"], toko["plugins"][0]["version"])
            self.assertEqual(plugin["name"], kemas.NAMA)
            for berkas in [AKAR / "SKILL.md"] + KHUSUS:
                self.assertEqual(z.read(berkas.relative_to(AKAR).as_posix()), berkas.read_bytes())
            self.assertFalse(any(s.startswith(("tests/", "evals/", "dist/", ".git/")) for s in z.namelist()))

    def test_tautan_unduhan_sesuai_versi_dan_nama_paket(self):
        sumber = json.loads((AKAR / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"][0]
        readme = (AKAR / "README.md").read_text(encoding="utf-8")
        for nama in ["UKBI-plugin.zip", kemas.NAMA + ".zip", kemas.NAMA + ".md"]:
            self.assertIn(f"({sumber['repository']}/releases/download/v{sumber['version']}/{nama})", readme)

    def test_gabungan_tidak_mengulang_konteks(self):
        kemas.buat_satu_berkas(self.tujuan)
        isi = self.tujuan.read_text(encoding="utf-8")
        self.assertEqual(isi.count(sinkron.konteks()), 1)
        self.assertNotIn(sinkron.PENUTUP, isi)
        self.assertNotIn("](skills/", isi)
        for nama, badan in kemas.khusus():
            self.assertIn(f"# {nama} · {badan[2:].strip()}", isi)
