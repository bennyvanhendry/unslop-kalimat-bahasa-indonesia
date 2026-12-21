#!/usr/bin/env python3
"""Buat berkas rilis di folder dist: zip untuk aplikasi Claude, dan satu berkas md untuk AI lain."""

import re
import zipfile
from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
NAMA = "unslop-kalimat-bahasa-indonesia"
ISI = ("SKILL.md", "LICENSE", "references/*.md", "scripts/cek_kata.py", "scripts/periksa.py", "data/*")


def buat_zip(tujuan):
    with zipfile.ZipFile(tujuan, "w", zipfile.ZIP_DEFLATED) as z:
        for pola in ISI:
            for berkas in sorted(AKAR.glob(pola)):
                z.write(berkas, f"{NAMA}/{berkas.relative_to(AKAR)}")


def buat_satu_berkas(tujuan):
    inti = (AKAR / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
    bagian = [
        "> Berkas gabungan untuk ChatGPT, Gemini, dan AI lain yang belum mendukung skill. "
        "Ikuti setiap kali menulis atau menyunting bahasa Indonesia. Perintah `python3` di dalamnya boleh dilewati.",
        inti,
    ]
    for berkas in sorted((AKAR / "references").glob("*.md")):
        bagian.append(f"<!-- {berkas.name} -->\n\n" + berkas.read_text(encoding="utf-8").strip())
    teks = "\n\n---\n\n".join(bagian) + "\n"
    # Tautan antarberkas tidak berguna di berkas gabungan. Sisakan namanya saja.
    teks = re.sub(r"\[([^\]]+)\]\((?!http)[^)]+\)", r"\1", teks)
    tujuan.write_text(teks, encoding="utf-8")


def main():
    dist = AKAR / "dist"
    dist.mkdir(exist_ok=True)
    buat_zip(dist / f"{NAMA}.zip")
    buat_satu_berkas(dist / f"{NAMA}.md")
    for berkas in sorted(dist.iterdir()):
        print(f"{berkas.relative_to(AKAR)} | {berkas.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
