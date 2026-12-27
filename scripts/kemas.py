#!/usr/bin/env python3
"""Kemas plugin UKBI, satu skill portabel, dan panduan Markdown gabungan."""

import json
import re
import zipfile
from pathlib import Path

if __package__:
    from .sinkron import AKAR, gabungkan, konteks, pisahkan
else:
    from sinkron import AKAR, gabungkan, konteks, pisahkan

# Pertahankan nama berkas yang sudah dipakai tautan unduhan rilis.
NAMA = "unslop-kalimat-bahasa-indonesia"
ISI = ("LICENSE", "references/*.md", "scripts/cek_kata.py", "scripts/periksa.py", "data/*.tsv", "data/README.md")


def khusus():
    panduan = konteks()
    for berkas in sorted(AKAR.glob("skills/*/SKILL.md")):
        isi = berkas.read_text(encoding="utf-8")
        if gabungkan(isi, panduan) != isi:
            raise ValueError(f"{berkas.parent.name} belum sinkron. Jalankan python3 scripts/sinkron.py")
        judul, sisa = pisahkan(isi.split("\n---\n", 1)[1].lstrip())
        yield berkas.parent.name, f"{judul}\n\n{sisa}"


def salin(z, pola, awalan=""):
    for bentuk in pola:
        for berkas in sorted(AKAR.glob(bentuk)):
            z.write(berkas, awalan + berkas.relative_to(AKAR).as_posix())


def buat_plugin(tujuan):
    sumber = json.loads((AKAR / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"][0]
    manifest = {k: sumber[k] for k in ("name", "version", "description", "author", "license", "homepage")}
    # Claude juga memindai skills/ secara otomatis pada plugin dengan manifest.
    manifest["skills"] = ["."]
    with zipfile.ZipFile(tujuan, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(".claude-plugin/plugin.json", json.dumps(manifest, ensure_ascii=False, indent=2))
        salin(z, ISI + ("README.md", "SKILL.md", "agents/openai.yaml", "skills/*/SKILL.md", "skills/*/agents/openai.yaml"))


def buat_zip(tujuan):
    # Aplikasi yang hanya menerima satu SKILL.md membaca subskill sebagai rujukan.
    inti = (AKAR / "SKILL.md").read_text(encoding="utf-8").replace("name: UKBI\n", "name: ukbi\n", 1)
    antarmuka = (AKAR / "agents/openai.yaml").read_text(encoding="utf-8").replace("$UKBI ", "$ukbi ")
    with zipfile.ZipFile(tujuan, "w", zipfile.ZIP_DEFLATED) as z:
        for nama, isi in khusus():
            rujukan = f"references/{nama}.md"
            inti = inti.replace(f"skills/{nama}/SKILL.md", rujukan)
            z.writestr("ukbi/" + rujukan, isi)
        z.writestr("ukbi/SKILL.md", inti)
        z.writestr("ukbi/agents/openai.yaml", antarmuka)
        salin(z, ISI, "ukbi/")


def buat_satu_berkas(tujuan):
    inti = (AKAR / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()
    bagian = [
        "> Ikuti panduan UKBI untuk hasil yang diminta. Cari bagian dengan nama yang sama di bawah. "
        "Perintah Python hanya tersedia dalam paket lengkap.",
        inti,
    ]
    for nama, isi in khusus():
        bagian.append(f"# {nama} · {isi[2:].strip()}")
    for berkas in sorted((AKAR / "references").glob("*.md")):
        bagian.append(f"<!-- {berkas.name} -->\n\n" + berkas.read_text(encoding="utf-8").strip())
    teks = "\n\n---\n\n".join(bagian) + "\n"
    teks = re.sub(r"\[([^\]]+)\]\((?!http)[^)]+\)", r"\1", teks)
    tujuan.write_text(teks, encoding="utf-8")


def main():
    dist = AKAR / "dist"
    dist.mkdir(exist_ok=True)
    for nama, buat in ((NAMA + ".zip", buat_zip), (NAMA + ".md", buat_satu_berkas), ("UKBI-plugin.zip", buat_plugin)):
        berkas = dist / nama
        buat(berkas)
        print(f"{berkas.relative_to(AKAR)} | {berkas.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
