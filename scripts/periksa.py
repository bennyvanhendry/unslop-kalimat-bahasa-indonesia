#!/usr/bin/env python3
"""Tandai bagian naskah Indonesia yang perlu dibaca ulang. Luring, tidak mengubah berkas.

Setiap tanda adalah petunjuk, bukan vonis. Keputusan tetap diambil setelah kalimatnya dibaca.
"""

import argparse
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cek_kata import DATA, bentuk_dasar, label, muat_frekuensi, muat_pilihan  # noqa: E402

# Bagian yang tidak ikut diperiksa gayanya. Diganti spasi agar nomor baris tetap sama.
PAGAR = re.compile(r"^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?(?:^ {0,3}\1[`~]*[ \t]*$|\Z)", re.M | re.S)
KODE = re.compile(r"(`+)[^`\n]+?\1")
TAUTAN = re.compile(r"""https?://[^\s<>"']+|(?<=\])\([^)\n]+\)""")
VARIABEL = re.compile(
    r"\{\{[^{}\n]+\}\}|\$?\{[A-Za-z_][\w.:-]*(?:![rsa])?(?::[^{}\n]+)?\}"
    r"|%(?:\([^)]+\)|\d+\$)?[-+0#]*\d*(?:\.\d+)?[sdif](?![A-Za-z])"
)
KUTIPAN = re.compile(r'“[^”\n]+”|"[^"\n]+"')

ANGKA = re.compile(
    r"(?<!\w)(?:Rp[ \t]*)?[+−-]?\d+(?:[.,:/-]\d+)*"
    r"(?:[ \t]*(?:%|°[CF]\b|(?:poin persentase|persen|juta|miliar|ribu|kg|mg|g|km|cm|mm|m|ml|L|liter|"
    r"menit|jam|detik|hari|pekan|minggu|bulan|tahun|WIB|WITA|WIT)\b))?"
)
BATAS = re.compile(
    r"\b(?:tidak semua|tidak boleh|belum tentu|paling (?:sedikit|banyak|lambat|cepat)|"
    r"lebih dari|kurang dari|hanya jika|tidak|tak|bukan|belum|tanpa|kecuali|jangan|wajib|"
    r"harus|boleh|dilarang|dapat|bisa|mungkin|pasti|hanya|semua|setiap|sebagian|jika|"
    r"sebelum|sesudah|setelah|hingga|sampai|minimal|maksimal|setidaknya|sedikitnya|"
    r"mulai dari|khusus|selama|paling lama|di atas|di bawah|gratis|berbayar|asalkan|"
    r"mohon|diminta|diharapkan|berhak|sebaiknya)\b",
    re.IGNORECASE,
)
STATUS = re.compile(
    r"\b(?:diduga|menduga|dugaan|diperkirakan|memperkirakan|menurut|dikabarkan|"
    r"dikonfirmasi|mengonfirmasi|dipastikan|memastikan|rencana(?:nya)?|direncanakan|"
    r"berencana|merencanakan|diusulkan|mengusulkan|usulan|ditargetkan|menargetkan|"
    r"diajukan|mengajukan|disetujui|menyetujui|ditolak|menolak|ditunda|menunda|"
    r"dibatalkan|membatalkan|dijadwalkan|menjadwalkan|menunggu|"
    r"akan|sedang|masih|sudah|telah)\b",
    re.IGNORECASE,
)
HUBUNGAN = re.compile(r"\b(?:karena|sebab|akibat|akibatnya|sehingga|menyebabkan|agar|supaya|berkat)\b", re.I)

KATA = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)*")
AKHIR_KALIMAT = re.compile(r"(?<=[.!?])[\"”']?\s+(?=[A-Z\"“])")
BARIS_BUKAN_PROSA = re.compile(r"^\s*(?:#|[-*•|>]|\d+[.)]\s)")
HARAPAN = re.compile(r"\b(?:semoga|diharapkan|berharap|mari|yuk|ayo|masa depan|saatnya|sekarang giliran\w*)\b", re.I)
PEPATAH = re.compile(r"^[A-Z][\w-]*(?: [\w-]+){1,2}, [\w-]+(?: [\w-]+){1,3}[.!]$")
BERTIGA = re.compile(r"(?<!, )\b[\w-]+(?: [\w-]+){0,5}, (?!dan |atau |serta )[\w-]+(?: [\w-]+){0,5},? (?:dan|atau|serta) ")
BUKAN_AKHIRAN_MU = {"bertemu", "ketemu", "menemu", "jamu", "menjamu", "tamu", "bertamu", "ilmu", "berilmu",
                     "temu", "semu", "jemu", "ramu", "meramu", "tamu-tamu"}
SAPAAN = {
    "Anda": re.compile(r"\banda\b", re.I),
    "kamu": re.compile(r"\bkamu\b", re.I),
    "lo": re.compile(r"\b(?:lo|lu|elo)\b"),
}
DIRI = {
    "saya": re.compile(r"\bsaya\b", re.I),
    "aku": re.compile(r"\baku\b", re.I),
    "gue": re.compile(r"\b(?:gue|gua|gw)\b", re.I),
}
KLAIM_JUDUL = re.compile(
    r"\b(?:rahasia|terbongkar|terungkap|bikin (?:kaget|melongo|syok)|wajib tahu|jarang diketahui|tak (?:akan )?percaya|"
    r"auto \w+|dijamin|paling|nomor satu|satu-satunya|100 ?%|gratis|ter(?:baik|murah|lengkap|enak|ampuh))\b",
    re.I,
)


def muat_pola(berkas=DATA / "pola.tsv"):
    hasil = []
    with open(berkas, encoding="utf-8") as f:
        for baris in f:
            if baris.startswith("#") or not baris.strip():
                continue
            jenis, batas, pola, saran = baris.rstrip("\n").split("\t")
            hasil.append((jenis, int(batas), re.compile(pola, re.I | re.M), saran))
    return hasil


def kosongkan(cocok):
    return re.sub(r"[^\n]", " ", cocok.group(0))


def kutipan_sisipan(cocok):
    """Kutipan di dalam kalimat dilewati karena milik orang lain. Baris yang seluruhnya kutipan tetap diperiksa."""
    teks, awal, akhir = cocok.string, cocok.start(), cocok.end()
    mulai = teks.rfind("\n", 0, awal) + 1
    selesai = teks.find("\n", akhir)
    luar = teks[mulai:awal] + teks[akhir: selesai if selesai >= 0 else len(teks)]
    return kosongkan(cocok) if len(KATA.findall(luar)) >= 4 else cocok.group(0)


def prosa(teks):
    """Teks dengan panjang dan nomor baris yang sama, tanpa kode, tautan, variabel, dan kutipan sisipan."""
    for bagian in (PAGAR, KODE, TAUTAN, VARIABEL):
        teks = bagian.sub(kosongkan, teks)
    return KUTIPAN.sub(kutipan_sisipan, teks)


def nomor_baris(teks, posisi):
    return teks.count("\n", 0, posisi) + 1


def cuplik(kata, batas=60):
    rapi = " ".join(kata.split())
    return rapi if len(rapi) <= batas else rapi[: batas - 3].rstrip() + "..."


def tandai_pola(teks, pola):
    for jenis, batas, bentuk, saran in pola:
        cocok = list(bentuk.finditer(teks))
        if len(cocok) < batas:
            continue
        kali = f" ({len(cocok)} kali)" if len(cocok) > 1 else ""
        yield nomor_baris(teks, cocok[0].start()), jenis, cuplik(cocok[0].group(0)) + kali, saran


def awal_kalimat(teks, posisi):
    sebelum = teks[:posisi].rstrip(" \t\"“'(*_")
    return not sebelum or sebelum[-1] in ".!?:\n"


def tandai_kata(teks, pilihan, ragam):
    dilewati = {"resmi": {"kaku", "resmi"}, "umum": {"resmi"}, "santai": set()}[ragam]
    dilewati.add("istilah")
    sudah = {}
    for cocok in KATA.finditer(teks):
        mentah = cocok.group(0)
        # Huruf kapital di tengah kalimat biasanya nama. Jangan dikoreksi.
        if mentah[0].isupper() and not awal_kalimat(teks, cocok.start()):
            continue
        if mentah == "anda":
            kunci, isi = "anda", ("Anda", "ejaan", "selalu berhuruf kapital")
        else:
            kunci = bentuk_dasar(mentah.lower(), pilihan)
            if kunci not in pilihan or pilihan[kunci][1] in dilewati:
                continue
            isi = pilihan[kunci]
        sudah.setdefault(kunci, [nomor_baris(teks, cocok.start()), isi, 0])[2] += 1
    for kata, (baris, (saran, jenis, catatan), jumlah) in sudah.items():
        kali = f" ({jumlah} kali)" if jumlah > 1 else ""
        pesan = f"Bentuk bakunya “{saran}”." if jenis == "ejaan" else f"Pilihan lain: {saran}."
        if catatan:
            pesan += " " + catatan[0].upper() + catatan[1:] + "."
        yield baris, jenis, kata + kali, pesan


def kalimat_prosa(teks):
    """Daftar (nomor baris, kalimat) dari baris prosa. Judul, daftar, tabel, dan kutipan blok dilewati."""
    hasil = []
    for nomor, baris in enumerate(teks.split("\n"), 1):
        if BARIS_BUKAN_PROSA.match(baris) or not baris.strip():
            continue
        hasil += [(nomor, k.strip()) for k in AKHIR_KALIMAT.split(baris.strip()) if len(KATA.findall(k)) >= 2]
    return hasil


def tandai_irama(teks):
    kalimat = kalimat_prosa(teks)
    if not kalimat:
        return
    panjang = [len(k.split()) for _, k in kalimat]
    jumlah_kata = sum(panjang)
    for (nomor, isi), n in zip(kalimat, panjang):
        if n > 30:
            yield nomor, "irama", cuplik(isi, 45), f"{n} kata dalam satu kalimat. Pecah bila memuat lebih dari satu gagasan."
    if len(panjang) >= 8 and statistics.pstdev(panjang) < 4:
        yield kalimat[0][0], "irama", "seluruh naskah", "Panjang kalimatnya hampir seragam. Gabungkan sebagian, pendekkan sebagian."
    pembuka = [KATA.findall(k)[0].lower() for _, k in kalimat]
    for i in range(len(pembuka) - 2):
        if pembuka[i] == pembuka[i + 1] == pembuka[i + 2]:
            yield kalimat[i][0], "irama", pembuka[i], "Tiga kalimat berurutan dibuka kata yang sama."
            break
    bertiga = len(BERTIGA.findall(teks))
    if bertiga >= 3 and bertiga / jumlah_kata > 1 / 80:
        yield 1, "irama", f"{bertiga} rincian berisi tiga", "Rincian yang selalu tiga terasa seperti rumus. Pakai sebanyak yang memang ada."
    nomor, akhir = kalimat[-1]
    if jumlah_kata >= 80 and HARAPAN.search(akhir):
        yield nomor, "penutup", cuplik(akhir), "Penutup berisi harapan atau ajakan umum. Berhenti di informasi terakhir yang berguna."
    elif jumlah_kata >= 60 and PEPATAH.match(akhir):
        yield nomor, "penutup", cuplik(akhir), "Penutup berpola pepatah. Kalau tidak menambah informasi, buang."


def tandai_sapaan(teks):
    pakai = [nama for nama, pola in SAPAAN.items() if pola.search(teks)]
    akhiran = [k for k in KATA.findall(teks) if len(k) > 4 and k.lower().endswith("mu") and k.lower() not in BUKAN_AKHIRAN_MU]
    if akhiran and "kamu" not in pakai:
        pakai.append("kamu")
    if len(pakai) > 1:
        yield 1, "sapaan", " dan ".join(pakai), "Sapaannya bercampur. Pilih satu untuk seluruh naskah."
    diri = [nama for nama, pola in DIRI.items() if pola.search(teks)]
    if len(diri) > 1:
        yield 1, "sapaan", " dan ".join(diri), "Kata ganti penulis bercampur. Pilih satu."


def tinjau(teks, ragam="umum", pola=None, pilihan=None):
    bersih = prosa(teks)
    temuan = [
        *tandai_pola(bersih, pola if pola is not None else muat_pola()),
        *tandai_kata(bersih, pilihan if pilihan is not None else muat_pilihan(), ragam),
        *tandai_irama(bersih),
        *tandai_sapaan(bersih),
    ]
    return sorted(temuan, key=lambda t: (t[0], t[1], t[2]))


def tinjau_judul(teks):
    """Setiap baris dibaca sebagai satu judul atau satu hook."""
    daftar = []
    for nomor, baris in enumerate(teks.split("\n"), 1):
        judul = re.sub(r"^\s*(?:[-*•#]+|\d+[.)])\s*", "", baris).strip().strip("*\"“”")
        if len(KATA.findall(judul)) >= 2:
            daftar.append((nomor, judul))
    for nomor, judul in daftar:
        n = len(judul.split())
        if n > 12 or len(judul) > 80:
            yield nomor, "judul", cuplik(judul, 45), f"{n} kata, {len(judul)} karakter. Cek batas ruang dan pertahankan informasi utama."
        klaim = KLAIM_JUDUL.search(judul)
        if klaim:
            yield nomor, "klaim", klaim.group(0), "Perlu bukti, atau ganti dengan isi yang sebenarnya."
        if re.search(r"\?\s+(?:Coba|Ini|Simak|Yuk|Begini|Mulai|Lakukan)\b", judul):
            yield nomor, "judul", cuplik(judul, 45), "Rumus \"X? Coba Y\". Tulis salah satunya saja."
    if len(daftar) >= 3:
        berdua = [n for n, j in daftar if re.search(r"\w: \w", j)]
        if len(berdua) * 3 >= len(daftar):
            yield berdua[0], "judul", f"{len(berdua)} dari {len(daftar)} bertitik dua", "Terlalu banyak judul dua bagian. Coba satu kalimat utuh."
        kata, kali = Counter(KATA.findall(j)[0].lower() for _, j in daftar).most_common(1)[0]
        if kali >= 3:
            yield daftar[0][0], "judul", f"{kali} pilihan dibuka \"{kata}\"", "Pilihannya mirip. Ganti sudutnya, bukan sinonimnya."


def unsur(teks):
    """Hal yang tidak boleh berubah tanpa sengaja saat menyunting."""
    hasil = {"kode-sebaris": [m[0] for m in KODE.finditer(PAGAR.sub("", teks))]}
    for nama, pola in (("variabel", VARIABEL), ("tautan", TAUTAN), ("kutipan", KUTIPAN),
                       ("angka-atau-satuan", ANGKA), ("batas-atau-kepastian", BATAS),
                       ("status-atau-sumber", STATUS), ("sebab-atau-tujuan", HUBUNGAN)):
        nilai = [m[0] for m in pola.finditer(teks)]
        hasil[nama] = [n.casefold() for n in nilai] if pola.flags & re.I else nilai
    return hasil


def beda(asal, hasil, istilah=None):
    """Kelompok unsur yang isi atau urutannya berubah: (nama, yang hilang, yang baru)."""
    lama, baru = unsur(asal), unsur(hasil)
    if istilah:
        lama["istilah-proyek"] = istilah.findall(asal)
        baru["istilah-proyek"] = istilah.findall(hasil)
    for nama in lama:
        if lama[nama] != baru[nama]:
            a, b = Counter(lama[nama]), Counter(baru[nama])
            yield nama, list((a - b).elements()), list((b - a).elements())


def kata_jarang(teks):
    kamus = muat_frekuensi()
    hasil = set()
    for kata in KATA.findall(prosa(teks)):
        if kata.islower() and len(kata) > 3:
            if label(kamus.get(bentuk_dasar(kata, kamus))) in ("sangat jarang", "belum ada data"):
                hasil.add(kata)
    return sorted(hasil)


def baca(jalur):
    return sys.stdin.read() if str(jalur) == "-" else Path(jalur).read_text(encoding="utf-8-sig")


def pola_istilah(daftar):
    """Cocokkan istilah proyek secara harfiah, termasuk kapital dan tanda baca."""
    pilihan = sorted({s.strip() for s in daftar if s.strip()}, key=len, reverse=True)
    if pilihan:
        return re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, pilihan)) + r")(?!\w)")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("naskah", help="Berkas teks UTF-8, atau - untuk membaca masukan standar")
    parser.add_argument("--asal", help="Naskah asal, untuk mencocokkan fakta sebelum dan sesudah disunting")
    parser.add_argument("--ragam", choices=("santai", "umum", "resmi"), default="umum")
    parser.add_argument("--istilah", action="append", default=[], metavar="TEKS",
                        help="Pertahankan nama atau frasa proyek persis seperti ini. Bisa diulang.")
    parser.add_argument("--judul", action="store_true", help="Baca setiap baris sebagai judul atau hook")
    parser.add_argument("--kata-jarang", action="store_true", help="Tampilkan juga kata yang jarang muncul atau tidak tercatat dalam data")
    parser.add_argument("--tanpa-cuplikan", action="store_true", help="Jangan cetak potongan naskah")
    args = parser.parse_args()
    try:
        teks = baca(args.naskah)
        asal = baca(args.asal) if args.asal else None
    except (OSError, UnicodeError):
        print("Berkas tidak terbaca. Periksa jalur, izin baca, dan format UTF-8.", file=sys.stderr)
        return 2

    istilah = pola_istilah(args.istilah)
    # Abaikan istilah dalam penilaian gaya saja. Bandingkan naskah asli saat memeriksa fakta.
    gaya = istilah.sub(kosongkan, teks) if istilah else teks
    temuan = tinjau(gaya, args.ragam) + (list(tinjau_judul(gaya)) if args.judul else [])
    for baris, jenis, cuplikan, saran in temuan:
        print(f"Baris {baris} | {jenis} | " + ("" if args.tanpa_cuplikan else f"{cuplikan} | ") + saran)
    if args.kata_jarang and not args.tanpa_cuplikan:
        jarang = kata_jarang(gaya)
        if jarang:
            print("Kata yang jarang muncul atau tidak tercatat dalam data: " + ", ".join(jarang))
    perubahan = list(beda(asal, teks, istilah)) if asal is not None else []
    for nama, hilang, muncul in perubahan:
        rincian = ""
        if not args.tanpa_cuplikan:
            rincian += f" | hilang: {', '.join(hilang)}" if hilang else ""
            rincian += f" | baru: {', '.join(muncul)}" if muncul else ""
        print(f"Cocokkan {nama}{rincian or ' | isi atau urutannya berubah'}")
    ringkas = ", ".join(f"{j} {n}" for j, n in Counter(t[1] for t in temuan).most_common()) or "tidak ada"
    print(f"Tanda: {ringkas}." + (f" Kelompok fakta yang berubah: {len(perubahan)}." if asal is not None else ""))
    return int(bool(temuan or perubahan))


if __name__ == "__main__":
    sys.exit(main())
