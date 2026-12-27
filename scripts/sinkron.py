#!/usr/bin/env python3
"""Sertakan bagian konteks dari skill utama agar setiap skill bisa dipasang sendiri."""

from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
JUDUL = "## Pahami tujuan dan proyek\n"
PENUTUP = "<!-- Akhir panduan bersama dari SKILL.md. Perbarui dengan scripts/sinkron.py. -->"


def konteks():
    isi = (AKAR / "SKILL.md").read_text(encoding="utf-8")
    awal = isi.index(JUDUL)
    return isi[awal:isi.index("\n## ", awal)].strip()


def pisahkan(isi):
    judul, sisa = isi.split("\n\n", 1)
    if sisa.startswith(JUDUL):
        if PENUTUP not in sisa:
            raise ValueError("Penanda akhir panduan bersama hilang")
        sisa = sisa.split(PENUTUP, 1)[1].lstrip()
    return judul, sisa


def gabungkan(isi, panduan):
    # Pisahkan metadata dahulu agar baris kosong di dalamnya tetap sah.
    metadata, badan = isi.split("\n---\n", 1)
    judul, sisa = pisahkan(badan.lstrip())
    return f"{metadata}\n---\n\n{judul}\n\n{panduan}\n\n{PENUTUP}\n\n{sisa}"


if __name__ == "__main__":
    panduan = konteks()
    for berkas in sorted(AKAR.glob("skills/*/SKILL.md")):
        isi = berkas.read_text(encoding="utf-8")
        baru = gabungkan(isi, panduan)
        if baru != isi:
            berkas.write_text(baru, encoding="utf-8")
            print(berkas.relative_to(AKAR))
