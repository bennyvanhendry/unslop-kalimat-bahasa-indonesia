#!/usr/bin/env python3
"""Bandingkan frekuensi kata dalam sampel teks film, berita, dan web. Hanya membaca data lokal."""

import argparse
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
IMBUHAN_AKHIR = ("nya", "lah", "kah", "pun", "ku", "mu")
RANAH = ("teks-film", "berita", "web")


def muat_frekuensi(berkas=DATA / "frekuensi-kata.tsv"):
    """Kembalikan frekuensi per sejuta kata sesuai urutan RANAH."""
    hasil = {}
    with open(berkas, encoding="utf-8") as f:
        for baris in f:
            if baris.startswith("#") or not baris.strip():
                continue
            kata, *angka = baris.rstrip("\n").split("\t")
            hasil[kata] = tuple(float(a) for a in angka)
    return hasil


def muat_pilihan(berkas=DATA / "pilihan-kata.tsv"):
    """Kembalikan {kata: (saran, jenis, catatan)}."""
    hasil = {}
    with open(berkas, encoding="utf-8") as f:
        for baris in f:
            if baris.startswith("#") or not baris.strip():
                continue
            kata, saran, jenis, *opsional = baris.rstrip("\n").split("\t", 3)
            catatan = opsional[0] if opsional else ""
            hasil[kata] = (saran, jenis, catatan)
    return hasil


def bentuk_dasar(kata, kamus):
    """Lepas satu imbuhan akhir bila bentuk utuhnya tidak ada di kamus."""
    if kata in kamus:
        return kata
    for akhir in IMBUHAN_AKHIR:
        if kata.endswith(akhir) and kata[: -len(akhir)] in kamus:
            return kata[: -len(akhir)]
    return kata


def nilai(angka):
    """Rata-rata dua ranah tertinggi. Kata yang hanya hidup di satu ranah nilainya ikut turun."""
    return sum(sorted(angka)[1:]) / 2


def label(angka, ranah=None):
    if angka is None:
        return "belum ada data"
    n = nilai(angka) if ranah is None else angka[RANAH.index(ranah)]
    if n == 0:
        return "tidak tercatat di sampel"
    if n >= 30:
        return "lazim"
    if n >= 8:
        return "cukup lazim"
    return "jarang" if n >= 1.5 else "sangat jarang"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kata", nargs="+", help="Satu atau beberapa kata, misalnya: mangkus efektif")
    parser.add_argument("--ranah", choices=RANAH, help="Hitung label dari satu kolom frekuensi")
    args = parser.parse_args()
    frekuensi, pilihan = muat_frekuensi(), muat_pilihan()
    kolom = args.ranah or " / ".join(RANAH)
    print(f"kata | {kolom} per sejuta kata | frekuensi dalam sampel | saran penyunting")
    for mentah in args.kata:
        kata = mentah.lower().strip()
        dasar = bentuk_dasar(kata, frekuensi)
        angka = frekuensi.get(dasar)
        data = (angka[RANAH.index(args.ranah)],) if angka and args.ranah else angka
        tampil = " / ".join(f"{a:g}" for a in data) if data else "tidak masuk daftar"
        saran, jenis, catatan = pilihan.get(bentuk_dasar(kata, pilihan), ("", "", ""))
        petunjuk = f"{jenis}: {saran}" + (f" ({catatan})" if catatan else "") if saran else "-"
        nama = kata if dasar == kata else f"{kata} (data untuk {dasar})"
        print(f"{nama} | {tampil} | {label(angka, args.ranah)} | {petunjuk}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
