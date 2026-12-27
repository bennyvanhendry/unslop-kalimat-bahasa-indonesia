# Menyunting naskah

Berkas ini untuk naskah yang sudah ada: disunting, di-unslop, disederhanakan, atau diaudit.

## Batas pekerjaan

| Permintaan | Yang boleh berubah |
| --- | --- |
| "Perbaiki ejaannya" | ejaan dan tanda baca saja; kata dan urutannya tetap |
| "Rapikan", "biar enak dibaca" | susunan kalimat, pilihan kata |
| "Unslop", "jangan kayak AI" | susunan dan pilihan kata, ditambah pembuangan kalimat kosong |
| "Ringkas", "pendekkan" | panjang dan rincian sekunder, dengan tetap menjaga syarat yang menentukan makna |
| "Tulis ulang" | susunan gagasan, dengan fakta yang sama |
| "Periksa", "audit" | tidak ada; laporkan temuannya |

Kalimat yang sudah baik dibiarkan. Mengembalikan naskah tanpa perubahan adalah hasil yang sah.

**Periksa fungsi kalimatnya.** “Peserta diharapkan hadir sebelum pukul delapan” menyampaikan permintaan. “Peserta diharapkan merasa nyaman” bisa menyatakan tujuan panitia. Hapus hanya jika bagian itu tidak membantu penerima dan batas suntingan mengizinkannya.

**Suara penulis dipertahankan.** Sapaan, tingkat santai, dan kebiasaan yang disengaja tetap. Kalau pengguna memberi contoh tulisannya, contoh itu menang atas anjuran gaya di skill ini.

**Yang tidak disunting:** kutipan langsung, pasal hukum, syarat dan ketentuan, nama, istilah yang sudah ditetapkan, kode, dan bentuk salah yang sengaja diuji dalam soal. Kalau ada yang janggal di sana, laporkan.

## Urutan kerja

1. Baca sampai habis. Catat fakta, syarat, dan pengecualiannya.
2. Tandai bagian yang membingungkan atau berulang. Dalam audit, jelaskan dampaknya. Dalam revisi, ubah hanya bagian yang diizinkan.
3. Ucapkan maksud tiap kalimat yang tersisa, lalu tulis ulang yang kaku.
4. Cocokkan dengan naskah asal dari dua arah: apakah ada yang hilang, dan apakah pembaca sekarang bisa menyimpulkan hal yang tadinya tidak dinyatakan.

Yang paling sering bergeser tanpa disadari:

- Pelaku dan penerima: "Nina mengirim laporan kepada Sari".
- Batas: "paling lambat Jumat" mencakup Jumat, "sebelum Jumat" tidak.
- Cakupan: "tidak semua berkas lengkap" berbeda dari "semua berkas tidak lengkap".
- Kepastian: *dapat*, *harus*, *mungkin*, *dipercaya*, *belum*.
- Kewajiban: *mohon*, *diminta*, *wajib*. "Dapat mengajukan" bukan "berhak menerima".
- Hubungan: *setelah* menyatakan urutan, *karena* menyatakan sebab.

Kalau satu kalimat punya dua tafsir yang mengubah tanggung jawab atau hasil, tunjukkan keduanya. Tanyakan satu hal yang menentukan, dan selesaikan bagian yang sudah jelas.

## Menyerahkan hasil

Berikan naskah jadinya sesuai format yang diminta. Jika ada informasi yang perlu dikonfirmasi, pisahkan catatan itu dari teks siap pakai. Berikan daftar perubahan hanya jika diminta.

Untuk audit, tunjukkan bagian yang diperiksa, bukti dari konteks proyek, dan dampaknya bagi pembaca. Jika usulan pengganti diizinkan, berikan contoh seperlunya. Dahulukan masalah makna sebelum pilihan gaya.

## Banyak berkas dan teks terstruktur

- Pastikan bagian mana yang boleh berubah. Dalam JSON, HTML, atau lembar kerja, yang disunting nilai teksnya, sedangkan kunci, ID, dan kode dibiarkan.
- Kerjakan menurut kelompok yang muncul bersama di layar, supaya istilahnya seragam.
- Simpan naskah asalnya sampai hasilnya disetujui.
- Laporkan jumlah yang diperiksa, yang diubah, dan yang belum bisa dipastikan. Bedakan yang sudah dibaca dari yang baru diperiksa alat.
- Naskah privat tidak dikirim ke layanan pemeriksa di luar.

## Alat periksa

Python 3.9 atau lebih baru, tanpa pustaka tambahan, tanpa jaringan. Berkasnya hanya dibaca.

```sh
python3 scripts/periksa.py naskah.md
python3 scripts/periksa.py hasil.md --asal awal.md --istilah "Cek Data" --istilah "Rilis+"
python3 scripts/periksa.py caption.txt --ragam santai
python3 scripts/periksa.py judul.txt --judul
```

| Tanda | Artinya |
| --- | --- |
| kosong | kalimat atau frasa yang sering tidak berisi |
| kalke | kemungkinan tiruan bahasa Inggris |
| ulang | frasa yang terlalu sering dalam satu naskah |
| boros | bisa dipendekkan tanpa mengubah arti |
| ejaan | ejaan yang perlu diperiksa untuk tulisan baku |
| padanan, kaku, resmi | pilihan kata yang mungkin lebih sesuai untuk pembaca |
| irama, penutup | panjang kalimat, pembuka berulang, penutup kosong |
| sapaan | sapaan atau kata ganti bercampur |
| tanda | tanda baca |
| judul, klaim | hanya dengan `--judul` |

Dengan `--asal`, alat ini membandingkan angka, kutipan, tautan, variabel, dan kata yang menandai batas, status, sumber, sebab, atau tujuan. Cek misalnya apakah “diusulkan” berubah menjadi “disetujui” atau “karena” muncul tanpa dukungan bahan.

- Ulangi `--istilah` untuk setiap nama atau frasa yang perlu dipertahankan. Huruf besar dan kecil harus sama. Alat melewati istilah itu saat memeriksa gaya. Dengan `--asal`, alat juga melaporkan perubahan jumlah atau urutannya.
- Pilih `--ragam santai` untuk meninjau kata yang terasa resmi di obrolan. Pilih `--ragam resmi` untuk melewati saran berlabel *kaku* dan *resmi*. Tanpa opsi ini, alat memakai ragam umum.
- `--kata-jarang` menampilkan sebagian kata yang sangat jarang muncul atau belum tercatat dalam data. Istilah bidang seperti “peramban” bisa diperiksa terpisah dengan `python3 scripts/cek_kata.py peramban browser`.
- `--tanpa-cuplikan` menyembunyikan kutipan naskah, daftar kata, dan rincian perubahan.

Tanda bukan vonis. Alat ini tidak tahu siapa mengirim laporan kepada siapa, dan tidak bisa menilai apakah sebuah kalimat enak dibaca. Kode keluar 0 berarti tidak ada tanda, 1 ada yang perlu dilihat, 2 berkasnya bermasalah.
