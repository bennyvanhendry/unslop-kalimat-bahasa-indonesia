# Unslop Kalimat Bahasa Indonesia

Skill untuk AI agent supaya tulisannya dalam bahasa Indonesia terdengar seperti ditulis orang Indonesia: katanya lazim, kalimatnya mudah dipahami, tidak terasa terjemahan, dan tidak slop.

[![Bintang](https://img.shields.io/github/stars/bennyvanhendry/unslop-kalimat-bahasa-indonesia?style=flat&label=bintang)](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/stargazers)
[![Rilis](https://img.shields.io/github/v/release/bennyvanhendry/unslop-kalimat-bahasa-indonesia?label=rilis)](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/releases/latest)
[![Lisensi](https://img.shields.io/badge/lisensi-MIT-blue)](LICENSE)

> **Gaya AI yang sering muncul**
>
> Memilih sepatu lari bukan sekadar soal gaya, tetapi soal kenyamanan, keamanan, dan performa. Di artikel ini, kita akan membahas tuntas cara menemukan yang tepat untuk Anda.
>
> **Yang dituju skill ini**
>
> Sepatu lari sebaiknya dicoba sore hari. Kaki biasanya sedikit membesar sesudah dipakai seharian, jadi ukurannya tidak kesempitan waktu dibawa lari.

[Pasang](#cara-memasang) · [Pakai](#cara-memakai) · [Hasil uji](#hasil-uji) · [Isi repo](#isi-repo)

## Latar belakang

AI sekarang jarang salah eja dalam bahasa Indonesia, tetapi tulisannya masih sering terasa asing. Susunannya mengikuti kebiasaan tulisan Inggris, lalu diisi kata Indonesia. Kalimatnya benar, hanya saja tidak akan diucapkan siapa pun.

Menyuruh AI memakai bahasa baku belum menyelesaikan masalah, karena tidak semua kata baku lazim dipakai. *Mangkus* itu baku, tetapi sehari-hari orang bilang *efektif*. *Surel* juga baku, tetapi yang ditanyakan orang adalah alamat *email*.

Skill ini dibuat supaya agent bisa membedakan keduanya. Bahannya kaidah Badan Bahasa, penelitian tentang bahasa Indonesia sehari-hari, dan hitungan kata dari percakapan, berita, dan web.

## Manfaatnya

- **Kata yang dipilih dikenal pembaca.** Ada data frekuensi 34 ribu kata, jadi agent bisa mengecek kelaziman tanpa menebak.
- **Kalimatnya tidak terasa terjemahan.** Agent diminta membayangkan cara orang mengucapkannya dulu, baru menulis.
- **Faktanya dijaga.** Agent diminta tidak menambah atau mengubah angka, kutipan, janji, dan sebab, lalu mencocokkannya lagi dengan bahan.
- **Pola slop dikenali dari data.** Cirinya dihitung dari 3.000 pasang tulisan manusia dan ChatGPT.
- **Bisa untuk banyak jenis tulisan.** Judul, hook, caption, artikel, chat pelanggan, email, pengumuman, iklan, teks aplikasi, naskah suara, laporan, sampai terjemahan.

## Kalau terbantu, beri bintang

Klik **Star** di kanan atas halaman ini. Bintang membuat repo ini lebih mudah ditemukan orang lain yang mencari hal yang sama.

## Cara memasang

Pilih satu sesuai aplikasi yang kamu pakai, lalu mulai sesi atau chat baru.

### Claude Code

Ketik ini di Claude Code versi 2.1.275 ke atas:

```text
/plugin install unslop-kalimat-bahasa-indonesia --marketplace bennyvanhendry/unslop-kalimat-bahasa-indonesia
```

Untuk versi yang lebih lama:

```text
/plugin marketplace add bennyvanhendry/unslop-kalimat-bahasa-indonesia
/plugin install unslop-kalimat-bahasa-indonesia@unslop-indonesia
```

### Codex, Cursor, dan agent lain

Perlu [Node.js](https://nodejs.org). Perintah ini akan menanyakan agent mana yang mau dipasangi:

```sh
npx skills add bennyvanhendry/unslop-kalimat-bahasa-indonesia -g
```

Daftar agent yang didukung ada di [vercel-labs/skills](https://github.com/vercel-labs/skills).

### Aplikasi Claude di web dan desktop

1. Unduh [unslop-kalimat-bahasa-indonesia.zip](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/releases/latest/download/unslop-kalimat-bahasa-indonesia.zip). Jangan pakai tombol "Download ZIP" bawaan GitHub, karena nama foldernya berbeda.
2. Di pengaturan Claude, pastikan **Code execution and file creation** aktif.
3. Buka [claude.ai/plugins](https://claude.ai/plugins), klik **Add**, pilih **Upload plugin**, lalu pilih zip tadi. Kalau di menu samping masih ada **Customize**, jalurnya **Customize > Skills > + > Create skill > Upload a skill**.

### ChatGPT, Gemini, dan AI lain

Unduh [unslop-kalimat-bahasa-indonesia.md](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/releases/latest/download/unslop-kalimat-bahasa-indonesia.md). Semua panduannya sudah digabung di berkas itu. Lampirkan ke chat atau proyek, lalu minta AI mengikutinya setiap kali menulis bahasa Indonesia. Alat pengecek katanya tidak ikut.

### Manual

```sh
git clone https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia.git ~/.claude/skills/unslop-kalimat-bahasa-indonesia
```

Untuk agent lain, ganti `~/.claude/skills` dengan folder skill agent itu. Kalau mau memperbarui, jalankan `git pull` di foldernya.

## Cara memakai

Skill ini biasanya terpanggil sendiri saat agent menulis teks Indonesia. Bisa juga diminta langsung:

```text
Pakai skill unslop bahasa Indonesia. Buatkan 5 judul untuk artikel ini.
Unslop paragraf ini, faktanya jangan diubah.
```

Hasilnya lebih pas kalau kamu menyebutkan pembacanya, tempat tulisannya muncul, dan bagian yang tidak boleh berubah.

## Hasil uji

Diuji pada Desember 2026 dengan 12 soal yang tidak dipakai sebagai contoh di skill ini. Tiga juri AI memberi nilai 1 sampai 5 tanpa tahu tulisan mana yang memakai skill.

| Penulis | Alami | Bebas rasa terjemahan | Bebas pola mesin | Setia pada fakta | Dipilih terbaik |
| --- | --- | --- | --- | --- | --- |
| Opus 5.5, tanpa skill | 3,86 | 4,00 | 2,78 | 3,39 | 2 dari 36 |
| Opus 5.5, dengan skill | 4,86 | 4,92 | 4,67 | 4,67 | 34 dari 36 |
| Sonnet 5.5, tanpa skill | 3,61 | 3,75 | 2,83 | 3,94 | 4 dari 36 |
| Sonnet 5.5, versi awal skill | 4,11 | 4,22 | 3,97 | 4,94 | 12 dari 36 |
| Sonnet 5.5, dengan skill | 4,47 | 4,69 | 4,58 | 4,83 | 20 dari 36 |

Tulisan yang kalah kebanyakan terlalu kering. Sesudah itu diperbaiki, versi terbaru dipilih 15 dari 18 kali saat diadu dengan versi awal. Jurinya AI dan soalnya sedikit, jadi angka ini belum menggantikan penilaian pembaca sungguhan.

## Isi repo

| Berkas | Kegunaan |
| --- | --- |
| [SKILL.md](SKILL.md) | inti yang dibaca agent setiap kali skill dipakai |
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

Ada juga dua alat kecil. Keduanya butuh Python 3.9 ke atas, berjalan tanpa internet, dan hanya membaca berkas.

```sh
python3 scripts/cek_kata.py mangkus efektif   # seberapa sering kata ini dipakai
python3 scripts/periksa.py naskah.md          # tandai bagian yang perlu dibaca ulang
```

## Ikut memperbaiki

Menemukan kata yang janggal atau contoh yang kurang alami? [Buka issue](https://github.com/bennyvanhendry/unslop-kalimat-bahasa-indonesia/issues/new) dan sertakan kalimatnya. Masukan dari luar Jawa juga dicari, karena kata yang lazim di satu daerah belum tentu lazim di daerah lain.

Kalau mau mengubah sendiri, tambahkan baris di `data/pilihan-kata.tsv` atau `data/pola.tsv`, lalu jalankan:

```sh
python3 -B -m unittest discover -s tests
```

## Lisensi

Panduan dan kodenya berlisensi [MIT](LICENSE). Khusus `data/frekuensi-kata.tsv` lisensinya CC BY-SA 4.0, dan [asal datanya](data/README.md) perlu ikut disebut kalau dibagikan. Rujukan dan proyek sejenis yang membantu dicatat di [Sumber](references/sumber.md).
