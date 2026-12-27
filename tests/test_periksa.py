import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.cek_kata import bentuk_dasar, label, muat_frekuensi, muat_pilihan
from scripts.periksa import beda, kata_jarang, muat_pola, pola_istilah, tinjau, tinjau_judul, unsur

ROOT = Path(__file__).resolve().parents[1]


def jenis(teks, **opsi):
    return {j for _, j, _, _ in tinjau(teks, **opsi)}


def cuplikan(teks, **opsi):
    return " | ".join(c for _, _, c, _ in tinjau(teks, **opsi)).lower()


def kelompok(a, b):
    return {nama for nama, _, _ in beda(a, b)}


class Data(unittest.TestCase):
    def test_semua_baris_pola_sah(self):
        pola = muat_pola()
        self.assertGreater(len(pola), 50)
        for nama, batas, _, saran in pola:
            self.assertGreaterEqual(batas, 1)
            self.assertTrue(nama and saran)

    def test_saran_kata_tidak_menunjuk_kata_yang_juga_ditandai(self):
        pilihan = muat_pilihan()
        for kata, (saran, kelas, _) in pilihan.items():
            self.assertIn(kelas, {"padanan", "istilah", "ejaan", "resmi", "kaku"})
            for s in saran.lower().split(", "):
                self.assertFalse(s in pilihan and pilihan[s][1] in ("padanan", "ejaan"), f"{kata} -> {s}")

    def test_kelaziman(self):
        kamus = muat_frekuensi()
        self.assertEqual(label(kamus.get("efektif")), "lazim")
        self.assertEqual(label(kamus.get("mangkus")), "belum ada data")
        self.assertEqual(bentuk_dasar("tautannya", {"tautan": 1}), "tautan")

    def test_sampel_dan_padanan_terpisah(self):
        data = muat_frekuensi()
        self.assertEqual(label(data["gawai"], "teks-film"), "tidak tercatat di sampel")
        self.assertEqual(label(data["gawai"], "berita"), "cukup lazim")
        self.assertEqual(label(data["jikalau"], "web"), "lazim")
        self.assertEqual(label(data.get("mangkus"), "web"), "belum ada data")
        self.assertEqual(jenis("Cara ini mangkus."), {"padanan"})

    def test_angka_rujukan_cocok_dengan_data(self):
        data = muat_frekuensi()
        rujukan = (ROOT / "references/pilihan-kata.md").read_text(encoding="utf-8")
        tabel = re.findall(r"([a-z-]+) \((tidak ada|[\d,]+ / [\d,]+ / [\d,]+)\)", rujukan)
        self.assertGreaterEqual(len(tabel), 25)
        for kata, angka in tabel:
            with self.subTest(kata=kata):
                nilai = None if angka == "tidak ada" else tuple(float(a.replace(",", ".")) for a in angka.split(" / "))
                self.assertEqual(data.get(kata), nilai)


class PolaKalimat(unittest.TestCase):
    def test_kalke(self):
        for teks in ("Ini taman, di mana anak-anak bermain.", "Itulah mengapa sarapan penting.",
                     "Belanja tidak pernah semudah ini.", "Kalau ini terdengar akrab, kamu tidak sendirian.",
                     "Mari kita selami topiknya.", "Kue itu dibuat oleh saya."):
            with self.subTest(teks=teks):
                self.assertIn("kalke", jenis(teks))

    def test_bentuk_yang_sah_tidak_ditandai(self):
        for teks in ("Di mana payungmu disimpan?", "Yang mana ukuran yang cocok?", "Berkasnya sudah diterima.",
                     "Pameran dibuka oleh kepala desa.", "Hujan deras sehingga jalan tergenang."):
            with self.subTest(teks=teks):
                self.assertNotIn("kalke", jenis(teks))

    def test_pola_balik(self):
        self.assertIn("kosong", jenis("Kamu bukan kurang tidur. Kamu cuma kebanyakan main HP."))
        self.assertIn("kosong", jenis("Ini bukan soal malas, tapi soal cara memulai."))
        self.assertNotIn("kosong", jenis("Ini bukan payung saya."))

    def test_pola_yang_bergantung_pada_maksud_kalimat(self):
        for label, tandai, lewatkan in (
            ("kalke", "Saya mencoba untuk memahami.", "Saya berhenti untuk merokok."),
            ("kalke", "Banyak orang di luar sana juga bingung.", "Di luar sana hujan."),
            ("kalke", "Surat itu dikirim oleh kami.", "Surat itu dikirim oleh mereka."),
            ("kosong", "Beri tahu saya jika ada pertanyaan lain.", "Beri tahu saya kalau paketnya sudah sampai."),
            ("boros", "Para siswa-siswa berbaris.", "Ada beberapa kupu-kupu."),
        ):
            with self.subTest(teks=lewatkan):
                self.assertIn(label, jenis(tandai))
                self.assertNotIn(label, jenis(lewatkan))

    def test_cuplikan_menunjuk_ke_pola_yang_perlu_diperiksa(self):
        teks = "Ia berhenti untuk beristirahat.\nIa mencoba untuk berdiri."
        self.assertEqual([(b, c) for b, j, c, _ in tinjau(teks) if j == "kalke"], [(2, "mencoba untuk")])

    def test_ungkapan_yang_wajar_dalam_konteks(self):
        for teks in ("Bu, di mana loketnya?", "Di mana pun Anda berada, kabari kami.",
                     "Saya belum tahu yang mana pilihanmu.", "Ketika datang ke sekolah, saya melihat Ibu.",
                     "Toko tutup di akhir hari kerja.", "Peserta diharapkan hadir tepat waktu.",
                     "Kamu tidak sendirian.", "Pagar sudah dibuka sehingga Anda bisa lewat.",
                     "Bila Anda ingin menjamu kerabat, pesan tempat lebih dulu.",
                     "Pameran dibuka pada 5—10 April.", "Alamat surel tercantum di formulir.",
                     "Gunakan peramban di gawai Anda.", "Jikalau perlu, hubungi petugas."):
            with self.subTest(teks=teks):
                self.assertEqual(tinjau(teks), [])

    def test_awalan_dan_pengulangan(self):
        for kategori, tandai, lewatkan in (
            ("ejaan", "Masih harus mengantri.", "Mari mengantre di loket."),
            ("ejaan", "Antrian di kasir.", "Antrean di kasir."),
            ("ejaan", "Suratnya sudah ku baca.", "Suratnya sudah kubaca. Kau masih muda."),
            ("boros", "Ulangi kembali prosesnya.", "Kembali ke langkah pertama."),
            ("kalke", "Saya akan memberi Anda sebuah panggilan.", "Ia menerima panggilan telepon."),
            ("kalke", "Semoga surat ini menemukan Anda sehat.", "Semoga kabar Anda baik."),
            ("kalke", "Tim bekerja pada pengembangan situs.", "Dia bekerja pada malam hari."),
            ("kosong", "Raih peluang tanpa batas.", "Paket internet tanpa batas waktu."),
            ("ejaan", "Acara di tunda.", "Acara ditunda. Kami menunggu di luar."),
            ("boros", "Silakan turun ke bawah.", "Ia turun ke bawah jembatan."),
            ("boros", "Jumlahnya sekitar kurang lebih 40.", "Jumlahnya kurang lebih 40."),
            ("boros", "Keduanya saling menolong satu sama lain.", "Keduanya saling menolong."),
            ("boros", "Diskon hanya berlaku bagi anggota saja.", "Diskon hanya berlaku bagi anggota."),
            ("kalke", "Usul itu tidak membuat akal.", "Usul itu tidak masuk akal."),
            ("kalke", "Ia mengambil sebuah pandangan pada data.", "Ia mengambil keputusan."),
        ):
            with self.subTest(teks=tandai):
                self.assertIn(kategori, jenis(tandai))
                self.assertEqual(tinjau(lewatkan), [])

    def test_ambang_pengulangan(self):
        self.assertNotIn("ulang", jenis("Selain itu, tiketnya murah."))
        self.assertIn("ulang", jenis("Selain itu, tiketnya murah. Selain itu, tempatnya dekat."))

    def test_naskah_wajar_tanpa_tanda(self):
        teks = ("Pak Yusuf, motornya sudah selesai. Oli dan kampas rem depan sudah diganti, totalnya Rp185.000. "
                "Bisa diambil hari ini sampai jam 5 sore, Pak.")
        self.assertEqual(tinjau(teks), [])

    def test_kode_tautan_dan_kutipan_sisipan_dilewati(self):
        teks = ('Petugas menulis di laporannya "dalam rangka pemeliharaan" kemarin.\n'
                "`dalam rangka`\n~~~txt\ndalam rangka\n~~~\n````md\n```\ndalam rangka\n````\n"
                "Lihat https://contoh.id/dalam-rangka\nDalam rangka lomba, jalan ditutup.")
        self.assertEqual([(b, j) for b, j, _, _ in tinjau(teks) if j == "boros"], [(11, "boros")])

    def test_baris_yang_seluruhnya_kutipan_tetap_diperiksa(self):
        self.assertIn("kalke", jenis('1. "Kalau ini terdengar akrab, kamu tidak sendirian."'))

    def test_tanda_pisah(self):
        self.assertIn("tanda", jenis("Harganya naik\u2014stoknya menipis."))
        self.assertNotIn("tanda", jenis("Dia di peringkat ke-2 se-Indonesia, skornya 2-1."))


class PilihanKata(unittest.TestCase):
    def test_ejaan_dan_kata_jarang(self):
        self.assertIn("resiko", cuplikan("Ada resiko terlambat."))
        self.assertIn("mangkus", cuplikan("Cara ini mangkus."))
        self.assertIn("anda", cuplikan("Apakah anda sudah makan?"))
        self.assertEqual(jenis("Ada risiko terlambat."), set())

    def test_nama_di_tengah_kalimat_tidak_dikoreksi(self):
        self.assertNotIn("ejaan", jenis("Ia bekerja di PT Karir Maju."))

    def test_ragam(self):
        teks = "Apabila hujan, acaranya diundur."
        self.assertNotIn("resmi", jenis(teks))
        self.assertNotIn("resmi", jenis(teks, ragam="resmi"))
        self.assertIn("resmi", jenis(teks, ragam="santai"))

    def test_daftar_kata_jarang(self):
        self.assertEqual(kata_jarang("Rumahnya dekat pasar dan bangunannya adiluhung."), ["adiluhung"])

    def test_saran_membedakan_makna(self):
        for teks, petunjuk in (
            ("AC mengonsumsi listrik.", "memakai listrik"),
            ("Bantuan senilai Rp2 juta.", "bantuan"),
            ("Perbedaannya signifikan.", "statistik"),
            ("Kami ingin mengoptimalkan biaya.", "jika itu tujuannya"),
        ):
            with self.subTest(teks=teks):
                saran = " ".join(s for _, _, _, s in tinjau(teks, ragam="santai"))
                self.assertIn(petunjuk, saran)
                self.assertEqual(tinjau(teks, ragam="resmi"), [])


class Irama(unittest.TestCase):
    def test_sapaan_bercampur(self):
        self.assertIn("sapaan", jenis("Anda bisa mulai besok. Tabunganmu akan bertambah."))
        self.assertNotIn("sapaan", jenis("Kami bertemu tamu yang membawa ilmu."))

    def test_penutup(self):
        isi = "Air mati pada Sabtu pagi karena pipa di jalan depan diganti oleh petugas. " * 7
        self.assertIn("penutup", jenis(isi + "Semoga semua warga maklum."))
        self.assertIn("penutup", jenis(isi + "Beras awet, dapur pun tenang."))
        self.assertNotIn("penutup", jenis(isi + "Petugas selesai bekerja pukul dua siang."))

    def test_kalimat_panjang(self):
        self.assertIn("irama", jenis("Kami " + "berjalan jauh " * 16 + "sampai sore."))


class Judul(unittest.TestCase):
    def tanda(self, teks):
        return {j for _, j, _, _ in tinjau_judul(teks)}

    def test_judul_wajar(self):
        self.assertEqual(self.tanda("Warga Perbaiki Jembatan Gantung\nCara Menyimpan Ikan di Kulkas\nHarga Cabai Naik Lagi"), set())

    def test_rumus_klaim_dan_kemiripan(self):
        self.assertIn("judul", self.tanda("Tagihan Bengkak? Coba Cara Ini"))
        self.assertIn("klaim", self.tanda("Kopi Terenak dan Nomor Satu di Kota"))
        self.assertIn("judul", self.tanda("Cara Hemat Air\nCara Hemat Listrik\nCara Hemat Gas"))
        self.assertIn("judul", self.tanda("Hemat Air: Cara Mudah\nHemat Gas: Cara Aman\nMencuci Lebih Jarang"))


class Makna(unittest.TestCase):
    def test_istilah_proyek_persis_dan_urut(self):
        pola = pola_istilah(["Rilis+", "Rilis", "Cek Data", "Rilis+"])
        self.assertEqual(pola.findall("Rilis+ Cek Data rilis+ Rilisan Cek Dataku"), ["Rilis+", "Cek Data"])
        self.assertEqual(list(beda("Rilis+ Cek Data", "Cek Data Rilis+", pola)), [("istilah-proyek", [], [])])
        self.assertIn(("istilah-proyek", ["Cek Data"], []), list(beda("Cek Data Cek Data", "Cek Data", pola)))

    def test_status_berita_dan_keputusan(self):
        for awal, hasil in (("Jembatan diduga retak.", "Jembatan retak."),
                            ("Warga menduga jembatan retak.", "Jembatan retak."),
                            ("Panitia berencana menunda rapat.", "Panitia menunda rapat."),
                            ("Menurut warga, pasar tutup.", "Pasar tutup."),
                            ("Dana diusulkan.", "Dana disetujui."),
                            ("Pesanan akan dikirim.", "Pesanan sudah dikirim.")):
            self.assertIn("status-atau-sumber", kelompok(awal, hasil))
        self.assertFalse(kelompok("DIDUGA retak.", "Diduga retak."))

    def test_syarat_penawaran_dan_tujuan(self):
        for awal, hasil in (("Harga mulai dari Rp50.000", "Harga Rp50.000"),
                            ("Khusus anggota", "Anggota"), ("Gratis ongkir", "Ongkir"),
                            ("Belanja di atas Rp50.000", "Belanja Rp50.000"),
                            ("Selama persediaan ada", "Persediaan ada")):
            self.assertIn("batas-atau-kepastian", kelompok(awal, hasil))
        self.assertIn("sebab-atau-tujuan", kelompok("Hujan. Acara ditunda.", "Acara ditunda karena hujan."))
        self.assertIn("sebab-atau-tujuan", kelompok("Agar hemat.", "Sehingga hemat."))

    def test_batas(self):
        for a, b in (("maksimal 4", "minimal 4"), ("tidak semua", "semua tidak"), ("belum tentu", "pasti"),
                     ("boleh", "harus"), ("paling lambat Jumat", "sebelum Jumat")):
            with self.subTest(a=a):
                self.assertIn("batas-atau-kepastian", kelompok(a, b))

    def test_nilai_dan_satuan(self):
        for a, b in (("3,5 kg", "3,5 g"), ("10%", "10 poin persentase"), ("Rp12.500", "Rp1.250"), ("-4", "4"),
                     ("10.30 WIB", "10.30 WITA"), ("20 dari 60", "60 dari 20"), ("2 hari", "2 jam")):
            with self.subTest(a=a):
                self.assertIn("angka-atau-satuan", kelompok(a, b))

    def test_yang_hilang_dan_yang_baru_disebut(self):
        hasil = {nama: (hilang, baru) for nama, hilang, baru in beda("Naik 15% jadi 1.250.", "Naik jadi 1.300.")}
        self.assertEqual(hasil["angka-atau-satuan"], (["15%", "1.250"], ["1.300"]))

    def test_variabel(self):
        for v in ("{nama}", "{{ jumlah }}", "${saldo}", "%s", "%1$d", "%(tanggal)s"):
            with self.subTest(v=v):
                self.assertIn("variabel", kelompok(v + " " + v, v))
        self.assertEqual(unsur("10% dari 50, 20% sisanya")["variabel"], [])
        self.assertIn("variabel", kelompok("{nama}", "{Nama}"))

    def test_unsur_teknis(self):
        self.assertIn("tautan", kelompok("[buka](/info)", "[buka](/lain)"))
        self.assertIn("tautan", kelompok("https://example.org/a", "https://example.org/b"))
        self.assertIn("kutipan", kelompok("“Ia datang.”", "“Ia pergi.”"))
        self.assertIn("kode-sebaris", kelompok("`--info`", "`--help`"))

    def test_suntingan_gaya_tidak_dilaporkan_sebagai_fakta(self):
        self.assertEqual(kelompok("Silakan melakukan pembayaran 3 hari sebelum acara.",
                                  "Silakan bayar 3 hari sebelum acara."), set())

    def test_batas_kemampuan(self):
        # Alat ini tidak menilai siapa yang melakukan tindakan.
        self.assertEqual(kelompok("Ida menelepon Ira.", "Ira menelepon Ida."), set())


class Antarmuka(unittest.TestCase):
    def jalankan(self, skrip, *args, masukan=None):
        return subprocess.run([sys.executable, "-B", str(ROOT / "scripts" / skrip), *map(str, args)],
                              capture_output=True, text=True, check=False, input=masukan)

    def test_tanpa_cuplikan_tidak_membocorkan_naskah(self):
        with tempfile.TemporaryDirectory() as d:
            asal, hasil = Path(d) / "asal.md", Path(d) / "hasil.md"
            asal.write_text("PenandaUji harus membayar 3 hari sebelumnya.", encoding="utf-8")
            hasil.write_text("PenandaUji boleh membayar 4 hari sebelumnya. Itulah mengapa PenandaUji resiko.", encoding="utf-8")
            isi = [p.read_bytes() for p in (asal, hasil)]
            r = self.jalankan("periksa.py", hasil, "--asal", asal, "--tanpa-cuplikan")
            self.assertEqual(r.returncode, 1)
            self.assertNotIn("PenandaUji", r.stdout + r.stderr)
            self.assertNotIn("resiko", r.stdout)
            self.assertEqual(isi, [p.read_bytes() for p in (asal, hasil)])

    def test_kode_keluar(self):
        self.assertEqual(self.jalankan("periksa.py", "-", masukan="Bukunya sudah dikirim.").returncode, 0)
        self.assertEqual(self.jalankan("periksa.py", "-", masukan="Ada resiko.").returncode, 1)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(self.jalankan("periksa.py", Path(d) / "tidak-ada.txt").returncode, 2)

    def test_cek_kata(self):
        r = self.jalankan("cek_kata.py", "luring", "offline")
        self.assertEqual(r.returncode, 0)
        self.assertIn("offline, tatap muka", r.stdout)

    def test_cek_kata_per_ranah(self):
        r = self.jalankan("cek_kata.py", "--ranah", "berita", "gawai", "gawainya", "mangkus")
        self.assertEqual(r.returncode, 0)
        self.assertIn("gawai | 11 | cukup lazim | istilah", r.stdout)
        self.assertIn("gawainya (data untuk gawai)", r.stdout)
        self.assertIn("mangkus | tidak masuk daftar | belum ada data | padanan", r.stdout)

    def test_istilah_hanya_dilewati_saat_memeriksa_gaya(self):
        args = ["periksa.py", "-", "--istilah", "Resiko Plus", "--istilah", "Mangkus+"]
        self.assertEqual(self.jalankan(*args, masukan="Resiko Plus. Mangkus+.").returncode, 0)
        r = self.jalankan(*args, masukan="Resiko Plus. Ada resiko.")
        self.assertIn("ejaan | resiko |", r.stdout)
        with tempfile.TemporaryDirectory() as d:
            asal = Path(d) / "asal.md"
            asal.write_text("Resiko Plus.", encoding="utf-8")
            r = self.jalankan(*args, "--asal", asal, "--tanpa-cuplikan", masukan="Risiko Plus.")
            self.assertEqual(r.returncode, 1)
            self.assertIn("istilah-proyek", r.stdout)
            self.assertNotIn("Plus", r.stdout)


if __name__ == "__main__":
    unittest.main()
