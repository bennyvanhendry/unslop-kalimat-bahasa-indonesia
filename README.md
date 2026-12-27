# UKBI · Unslop Kalimat Bahasa Indonesia

UKBI membantu menulis dan menyunting bahasa Indonesia yang lazim dipakai pembaca. Pakai `/UKBI` untuk memilih panduan secara otomatis atau panggil salah satu dari 13 skill khusus. Setiap skill memeriksa tujuan pengguna, konteks proyek, dan batas revisi sebelum mengubah tulisan.

[![Bintang](https://img.shields.io/github/stars/bennyvanhendry/unslop-kalimat-bahasa-indonesia?style=flat&label=bintang)](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/stargazers)
[![Rilis](https://img.shields.io/github/v/release/bennyvanhendry/unslop-kalimat-bahasa-indonesia?label=rilis)](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/releases/latest)
[![Lisensi](https://img.shields.io/badge/lisensi-MIT-blue)](LICENSE)

[Daftar perintah](#daftar-perintah) · [Cara memasang](#cara-memasang) · [Cara kerja](#cara-kerja) · [Pengujian](#pengujian) · [Isi repo](#isi-repo)

**UKBI 2.1.0** bisa diunduh sebagai [plugin Claude Code](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/releases/download/v2.1.0/UKBI-plugin.zip), [skill portabel](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/releases/download/v2.1.0/unslop-kalimat-bahasa-indonesia.zip), atau [panduan Markdown](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/releases/download/v2.1.0/unslop-kalimat-bahasa-indonesia.md).

## Daftar perintah

Nama di kolom kiri bisa diketik di Claude Code. Di Codex, pilih lewat `/skills` atau ganti garis miring dengan `$`, misalnya `$UKBI-promosi`.

| Perintah | Kapan dipakai |
| --- | --- |
| [`/UKBI`](SKILL.md) | Pilih panduan dari tujuan pengguna atau buat beberapa bentuk tulisan dari bahan yang sama. |
| [`/UKBI-artikel`](skills/UKBI-artikel/SKILL.md) | Susun penjelasan, opini, blog, judul, atau pembuka dari pertanyaan pembaca. |
| [`/UKBI-berita`](skills/UKBI-berita/SKILL.md) | Tulis berita dengan menjaga sumber, kutipan, kronologi, dan status peristiwa. |
| [`/UKBI-ui`](skills/UKBI-ui/SKILL.md) | Cocokkan kalimat tombol, pesan kesalahan, dan notifikasi dengan keadaan layar. Pertahankan kunci dan variabel JSON. |
| [`/UKBI-panduan`](skills/UKBI-panduan/SKILL.md) | Susun tutorial, SOP, atau bantuan saat pengguna menemui kendala. |
| [`/UKBI-vo`](skills/UKBI-vo/SKILL.md) | Sesuaikan voice over dan dubbing dengan waktu, penutur, dan cara pengucapan. |
| [`/UKBI-video`](skills/UKBI-video/SKILL.md) | Buat hook atau susun urutan gambar, narasi, dan teks layar. |
| [`/UKBI-promosi`](skills/UKBI-promosi/SKILL.md) | Sesuaikan penawaran, iklan, atau halaman produk dengan calon pembeli dan syarat promo. |
| [`/UKBI-analisis`](skills/UKBI-analisis/SKILL.md) | Cari penyebab kalimat terasa janggal, bandingkan versi, dan jelaskan dampaknya bagi pembaca. |
| [`/UKBI-sunting`](skills/UKBI-sunting/SKILL.md) | Rapikan, ringkas, atau terjemahkan teks umum sesuai batas perubahan. |
| [`/UKBI-caption`](skills/UKBI-caption/SKILL.md) | Lengkapi foto, dokumentasi, dan unggahan komunitas. |
| [`/UKBI-pesan`](skills/UKBI-pesan/SKILL.md) | Balas chat dan keluhan, tulis email, surat, atau pengumuman. |
| [`/UKBI-laporan`](skills/UKBI-laporan/SKILL.md) | Bedakan hasil, usulan, keputusan, dan penugasan dalam laporan atau notulen. |
| [`/UKBI-materi`](skills/UKBI-materi/SKILL.md) | Sesuaikan pelajaran, soal, dan pembahasan dengan tingkat pemahaman peserta. |

## Cara memakai

Sebutkan proyek atau berkas bila belum jelas dari percakapan. Sertakan batasan yang penting, misalnya bagian yang boleh berubah, nama tombol, atau durasi.

```text
/UKBI Perbaiki halaman pendaftaran proyek Ruang Warga. Pertahankan istilah yang dipakai di formulir.

/UKBI-analisis Bandingkan dua versi pesan ini dengan alur pembatalan di aplikasi. Jangan ubah berkas dulu.

/UKBI-promosi Buat caption untuk toko roti kami. Satu kotak isi 6 roti seharga Rp36.000. Gratis ongkir ke Kelurahan Melati sampai Minggu untuk pembelian minimal 2 kotak.

/UKBI-vo Ubah pengumuman ini jadi narasi sekitar 20 detik. Pertahankan jadwal dan syaratnya.
```

## Cara kerja

1. **Kenali tujuan.** Bedakan permintaan untuk menulis, menilai, menerjemahkan, atau merevisi bagian tertentu.
2. **Pastikan proyeknya.** Gunakan proyek yang ditunjuk pengguna. Baca petunjuk proyek, teks sekitarnya, dan contoh yang relevan bila tersedia. Jika ada dua kemungkinan proyek, tanyakan dahulu. Teks lepas bisa langsung dikerjakan.
3. **Pilih panduan sesuai hasil akhir.** Berita yang diubah menjadi narasi mengikuti panduan suara. Sumber dan tingkat kepastian beritanya tetap dijaga.
4. **Periksa maknanya.** Bandingkan apa yang mungkin dipahami pembaca dengan tujuan pengguna. Pertahankan kalimat yang sudah tepat. Untuk audit, jelaskan masalah dan bukti yang mendasari penilaian.
5. **Cek hasil sesuai tempatnya.** Baca tombol bersama pesan di layar, cocokkan waktu dialog, atau periksa syarat penawaran. Ikuti format yang diminta.

### Satu situasi, beberapa hasil

Dalam sebuah aplikasi, pengguna bisa mengajukan jadwal pemakaian ruangan. Pengelola gedung masih harus menyetujuinya. Setelah pengguna menekan **Ajukan jadwal**, status berubah menjadi **Menunggu persetujuan**.

| Kebutuhan | Hasil yang sesuai |
| --- | --- |
| Tombol | Ajukan jadwal |
| Pesan sesudah tombol ditekan | Jadwal sudah diajukan. Tunggu persetujuan pengelola gedung. |
| Langkah tutorial | Pilih **Ajukan jadwal**. Pastikan statusnya berubah menjadi **Menunggu persetujuan**. |
| Analisis draf “Ruangan berhasil dipesan” | Kalimat ini bisa membuat pengguna mengira ruangan sudah pasti tersedia. Pengelola gedung masih perlu menyetujui pengajuan. |

Jika agen tidak bisa mengakses proyek, sertakan bagian yang relevan. Panduan tidak memberi agen akses baru ke berkas, situs, atau akun.

## Cara memasang

Pilih satu cara untuk tiap aplikasi. Perintah lokal dijalankan dari folder repo yang memuat versi UKBI. Setelah memasang, mulai sesi baru.

### Claude Code

Untuk memasang dari GitHub, jalankan dua perintah berikut di Claude Code.

```text
/plugin marketplace add bennyvanhendry/unslop-kalimat-bahasa-indonesia
/plugin install unslop-kalimat-bahasa-indonesia@unslop-indonesia
```

Jika sudah mengunduh `UKBI-plugin.zip`, coba dengan `claude --plugin-dir ./UKBI-plugin.zip` dari folder unduhan. Untuk membuat paket sendiri, jalankan dari folder repo.

```sh
python3 -B scripts/kemas.py
claude --plugin-dir ./dist/UKBI-plugin.zip
```

Untuk memasang dari salinan lokal, ganti nama repo pada perintah pertama dengan jalur lengkap folder repo. Jika nama singkat bertabrakan dengan perintah lain, gunakan nama lengkap seperti `/unslop-kalimat-bahasa-indonesia:UKBI-promosi`. Lihat [cara Claude Code memberi nama perintah](https://code.claude.com/docs/en/skills).

### Codex

Jika repo sudah ditautkan dari `~/.agents/skills/`, cukup perbarui salinan itu. Untuk pemasangan baru dari GitHub, gunakan [Node.js](https://nodejs.org) dan [skills](https://github.com/vercel-labs/skills).

```sh
npx skills add bennyvanhendry/unslop-kalimat-bahasa-indonesia --skill UKBI -a codex -g
```

Untuk memasang dari folder repo, ganti `bennyvanhendry/unslop-kalimat-bahasa-indonesia` dengan `.`. Codex CLI 0.180.0 membaca subskill dari folder utama. Memasang seluruh subskill lagi dengan `--full-depth` bisa menggandakan daftar. Cek lewat `/skills` atau ketik `$UKBI`. Lihat [panduan skill Codex](https://developers.openai.com/codex/skills/).

### Aplikasi lain

Pilih format yang diterima aplikasi dari [rilis terbaru](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/releases/latest).

| Berkas | Isi |
| --- | --- |
| `UKBI-plugin.zip` | Plugin Claude dengan 14 perintah. |
| `unslop-kalimat-bahasa-indonesia.zip` | Satu skill dengan 13 panduan dalam folder rujukan. Nama tampilnya UKBI. ID internal `ukbi` mengikuti [standar Agent Skills](https://agentskills.io/specification) untuk aplikasi yang mewajibkan huruf kecil. |
| `unslop-kalimat-bahasa-indonesia.md` | Panduan gabungan untuk dilampirkan ke chat. Sebut bagian yang ingin dipakai. Berkas ini tidak memasang perintah atau menyertakan alat Python. |

## Pengujian

Uji otomatis memeriksa pola kalimat, perubahan fakta yang bisa dikenali alat, kesesuaian nama dan tujuan tautan, panduan bersama, serta isi paket. Uji ini memakai Python 3.9 atau lebih baru dan bisa dijalankan tanpa internet.

```sh
python3 -B -m unittest discover -s tests
```

Untuk menilai hasil tulisan, gunakan [18 skenario](evals/) dan [latihan penyuntingan](tests/skenario.md). Buka sesi baru untuk tiap permintaan. Berikan isi `prompt.md` tanpa kriteria penilaian, lalu cocokkan jawaban dengan `graders/`. Periksa terutama tujuan pengguna, batas revisi, ketepatan fakta, dan kelaziman kalimat. Perkiraan durasi suara tetap perlu dicoba dengan penutur aslinya.

Pada audit 2.1.0, agen yang memakai `UKBI-analisis` menandai 20 dari 20 kalimat yang perlu ditinjau dalam satu uji terpisah. Skrip `periksa.py` menandai 5 dari 20. Keduanya membiarkan 20 kalimat yang sudah wajar. Kalimat uji dan penilaian awalnya dibuat oleh agen lain. Ini uji kecil dengan contoh buatan. Baca naskah secara utuh, terutama untuk menilai terjemahan harfiah, nada, dan ketepatan makna.

<details>
<summary>Hasil uji versi lama sebelum UKBI dipecah menjadi beberapa skill</summary>

Pada Desember 2026, tiga juri AI menilai 12 soal dengan skala 1 sampai 5 tanpa mengetahui tulisan mana yang memakai skill. Angka ini hanya berlaku untuk versi yang diuji saat itu.

| Penulis | Alami | Bebas rasa terjemahan | Bebas pola mesin | Setia pada fakta | Dipilih terbaik |
| --- | --- | --- | --- | --- | --- |
| Opus 5.5, tanpa skill | 3,86 | 4,00 | 2,78 | 3,39 | 2 dari 36 |
| Opus 5.5, dengan skill | 4,86 | 4,92 | 4,67 | 4,67 | 34 dari 36 |
| Sonnet 5.5, tanpa skill | 3,61 | 3,75 | 2,83 | 3,94 | 4 dari 36 |
| Sonnet 5.5, versi awal skill | 4,11 | 4,22 | 3,97 | 4,94 | 12 dari 36 |
| Sonnet 5.5, dengan skill | 4,47 | 4,69 | 4,58 | 4,83 | 20 dari 36 |

Tulisan yang kalah kebanyakan terlalu kering. Setelah diperbaiki, versi yang diuji saat itu dipilih 15 dari 18 kali saat diadu dengan versi awal. Jurinya AI dan soalnya sedikit, jadi angka ini belum menggantikan penilaian pembaca sungguhan.

</details>

## Isi repo

| Berkas | Kegunaan |
| --- | --- |
| [SKILL.md](SKILL.md) | cara memahami tujuan, memilih panduan, dan memeriksa hasil |
| [Skill khusus](skills/) | petunjuk, contoh, dan cara memeriksa hasil untuk tiap jenis tulisan |
| [Pilihan kata](references/pilihan-kata.md) | kata baku yang lazim dan yang jarang dipakai |
| [Kalimat dan paragraf](references/kalimat-dan-paragraf.md) | susunan alami, tiruan bahasa Inggris, menerjemahkan |
| [Ciri tulisan mesin](references/ciri-tulisan-mesin.md) | pola slop beserta angkanya, dan yang sering salah dituduh |
| [Judul dan hook](references/judul-dan-hook.md) | judul, hook, subjek email, batas klaim iklan |
| [Jenis tulisan](references/jenis-tulisan.md) | artikel, caption, iklan, naskah suara, chat, email, pengumuman, laporan |
| [Teks aplikasi](references/teks-aplikasi.md) | tombol, pesan, layar kosong, notifikasi |
| [Ragam dan sapaan](references/ragam-dan-sapaan.md) | resmi sampai santai, kata ganti, partikel |
| [Ejaan](references/ejaan.md) | bagian EYD V yang paling sering meleset |
| [Menyunting](references/menyunting.md) | batas suntingan, audit, banyak berkas |
| [Contoh](references/contoh.md) | contoh per jenis tulisan beserta bahannya |
| [Materi dan soal](references/materi-dan-soal.md) | modul, soal, dan pembahasan |
| [Sumber](references/sumber.md) | rujukan, data, dan batasnya |

## Alat pemeriksa

Kedua alat ini bekerja tanpa jaringan dan hanya membaca berkas.

```sh
python3 scripts/cek_kata.py --ranah berita gawai ponsel
python3 scripts/periksa.py naskah.md
python3 scripts/periksa.py hasil.md --asal awal.md --istilah "Ajukan jadwal" --istilah "Menunggu persetujuan"
```

Data frekuensi memuat 34.797 kata dari teks film, berita, dan web. Gunakan `--ranah` untuk memilih satu sampel. Saran penyunting ditampilkan terpisah. Bila menu aplikasi bernama **Beranda**, gunakan nama itu dalam petunjuk meski *beranda* jarang muncul dalam berita. Lihat [contoh pilihan kata](references/pilihan-kata.md) dan [cara membandingkan pemakaian](references/sumber.md#perbandingan-pemakaian).

Ulangi `--istilah` untuk nama fitur atau produk yang harus tetap sama. Dengan `--asal`, pemeriksa menandai perubahan istilah, hilangnya “diduga”, atau munculnya “karena”. Alat ini belum bisa menilai siapa yang melakukan tindakan atau memastikan bahwa dua kalimat bermakna sama. Lihat [batas pemeriksaan](references/menyunting.md#alat-periksa).

## Ikut memperbaiki

Jika ada kalimat yang janggal, [buka issue](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/issues/new) dan sertakan contoh yang sudah disamarkan, tujuan teks, serta calon pembacanya. Masukan dari berbagai daerah membantu kami membedakan kebiasaan setempat dari bahasa yang umum dipakai.

Panduan bersama bersumber dari bagian **Pahami tujuan dan proyek** di [SKILL.md](SKILL.md). Setelah mengubahnya, jalankan `python3 -B scripts/sinkron.py` lalu uji kembali. Setiap skill menyertakan bagian itu agar tetap bisa dipanggil sendiri. Aturan khusus tiap jenis tulisan disunting langsung di foldernya.

## Lisensi

Panduan dan kodenya berlisensi [MIT](LICENSE). Khusus `data/frekuensi-kata.tsv` lisensinya CC BY-SA 4.0, dan [asal datanya](data/README.md) perlu ikut disebut kalau dibagikan. Rujukan dan proyek sejenis yang membantu dicatat di [Sumber](references/sumber.md).
