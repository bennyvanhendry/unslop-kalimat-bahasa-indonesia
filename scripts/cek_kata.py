#!/usr/bin/env python3
"""Cek seberapa lazim sebuah kata dipakai orang Indonesia. Luring, hanya membaca berkas data."""

import argparse
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
IMBUHAN_AKHIR = ("nya", "lah", "kah", "pun", "ku", "mu")


def muat_frekuensi(berkas=DATA / "frekuensi-kata.tsv"):
    """Kembalikan {kata: (percakapan, berita, web)} dalam kemunculan per sejuta kata."""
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
            kata, saran, jenis, catatan = baris.rstrip("\n").split("\t")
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


def label(angka):
    if angka is None:
        return "nyaris tidak dipakai"
    n = nilai(angka)
    if n >= 30:
        return "lazim"
    if n >= 8:
        return "cukup lazim"
    return "jarang" if n >= 1.5 else "sangat jarang"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kata", nargs="+", help="Satu atau beberapa kata, misalnya: mangkus efektif")
    args = parser.parse_args()
    frekuensi, pilihan = muat_frekuensi(), muat_pilihan()
    print("kata | percakapan / berita / web per sejuta kata | kelaziman | saran")
    for mentah in args.kata:
        kata = mentah.lower().strip()
        dasar = bentuk_dasar(kata, frekuensi)
        angka = frekuensi.get(dasar)
        tampil = " / ".join(f"{a:g}" for a in angka) if angka else "tidak masuk daftar"
        saran, jenis, catatan = pilihan.get(bentuk_dasar(kata, pilihan), ("", "", ""))
        petunjuk = f"{jenis}: {saran}" + (f" ({catatan})" if catatan else "") if saran else "-"
        print(f"{kata} | {tampil} | {label(angka)} | {petunjuk}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
