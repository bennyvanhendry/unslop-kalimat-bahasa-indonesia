# Sumber dan cara mengukurnya

Rujukan awal diperiksa pada 22 Desember 2026. Audit pada 27 Desember 2026 menambahkan dua sampel pemakaian dan meninjau ulang hubungan antara frekuensi kata dan saran penyunting.

## Kaidah dan anjuran

| Rujukan | Dipakai untuk |
| --- | --- |
| [EYD Edisi V](https://ejaan.kemendikdasmen.go.id/eyd/) (Badan Bahasa, 2022) | ejaan, tanda baca, huruf kapital judul, angka |
| [KBBI VI Daring](https://kbbi.kemendikdasmen.go.id/) | bentuk baku dan makna |
| [Mustakim, *Bentuk dan Pilihan Kata*, bagian 3.3.1.6](https://badanbahasa.kemendikdasmen.go.id/resource/doc/files/Seri_Penyuluhan_Bahasa_Indonesia_Bentuk_dan_Pilihan_Kata.pdf#page=61) | pertimbangkan kata yang dikenal pembaca dan jelaskan istilah yang belum akrab |
| [Balai Bahasa Provinsi Maluku](https://balaibahasaprovinsimaluku.kemendikdasmen.go.id/2021/03/bahasa-indonesia-yang-baik-dan-benar/) | kaitan ragam bahasa dengan situasi dan hubungan antarpenutur |
| [Kata ganti dalam EYD V](https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/kata-ganti/) dan [Modul guru kelas VI](https://repositori.kemendikdasmen.go.id/22764/1/673.%20%5BWEB%5D%20Modul%20Guru%20Kelas%206%20Tema%207%20Subtema%203.pdf#page=44) | penulisan *ku-* dan contoh ejaan *antrean* |
| [Sasangka, *Kalimat*](https://repositori.kemendikdasmen.go.id/32804/) (Badan Bahasa, 2019) | subjek yang hilang, kesejajaran, penghubung ganda |
| [Suladi, *Paragraf*](https://repositori.kemendikdasmen.go.id/32805/) (Badan Bahasa, 2019) | kesatuan dan kepaduan paragraf |
| [*Buku Praktis Bahasa Indonesia* 1](https://id.wikisource.org/wiki/Buku_Praktis_Bahasa_Indonesia_1) dan [2](https://id.wikisource.org/wiki/Buku_Praktis_Bahasa_Indonesia_2) (Pusat Bahasa) | *di mana*, *yang mana*, *daripada*, jamak ganda, *sudah* dan *telah* |
| [Panduan gaya Indonesia, Microsoft](https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides) | memilih istilah yang populer, teks aplikasi |
| [Panduan gaya Indonesia, Mozilla](https://mozilla-l10n.github.io/styleguides/id/) | menerjemahkan menurut makna |
| [INA Digital Design System](https://design.inadigital.co.id/) | nada, layar kosong, pesan galat |
| [Etika Pariwara Indonesia, amendemen 2020](https://p3i-pusat.com/wp-content/uploads/2025/10/Etika-Pariwara-Indonesia-Amandemen-ed2020.pdf) | superlatif, gratis, garansi, kesaksian |
| [Narabahasa](https://narabahasa.id/) dan [Rubrik Bahasa](https://rubrikbahasa.wordpress.com/) | praktik penyuntingan |

## Penelitian

| Temuan | Rujukan |
| --- | --- |
| Pasif di- 29 sampai 33% dari kata kerja berawalan me- dan di- | [Shiohara, Sakon, Nomoto, 2019](https://tufs.repo.nii.ac.jp/record/1431/files/4_ShioharaSakonNomoto.pdf) |
| Pemakaian *aja*, *lagi*, *banget*, dan kata ganti dalam percakapan Jakarta | [Sneddon, *Colloquial Jakartan Indonesian*, 2006](https://openresearch-repository.anu.edu.au/items/87a2e806-d4d4-4861-a505-7ad605103a9a/full) |
| Kesan *gue* dan *lo* di luar Jakarta, fungsi partikel | [Djenar, Ewing, Manns, 2018](https://library.oapen.org/bitstream/20.500.12657/30042/1/650054.pdf) |
| 91,9% dari 160 responden memilih istilah Inggris untuk komputer | [Permatasari dan Wijana, 2018](https://jurnal.ugm.ac.id/jla/article/download/35431/pdf) |
| *Siniar* dikenali 96,7% responden, dipilih 3% | [Fadila dkk., 2026](https://ojs.unimal.ac.id/kande/article/download/30481/13129) |
| Judul klikbait berbahasa Indonesia | [William dan Sari, 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7479324/) |
| Klikbait menurunkan kepercayaan pembaca | [Molyneux dan Coddington, 2020](https://scholarshare.temple.edu/server/api/core/bitstreams/95732b36-027f-4d92-a036-66e06e07298c/content) |
| Pasangan teks manusia dan ChatGPT | [Wang dkk., M4, 2023](https://github.com/mbzuai-nlp/M4) |
| Detektor AI salah menuduh penulis yang bukan penutur asli | [Liang dkk., 2023](https://arxiv.org/abs/2304.02819) |
| Ciri tulisan AI secara umum | [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) |

## Data kelaziman

`data/frekuensi-kata.tsv` memuat 34.797 kata dengan jumlah kemunculan per sejuta kata.

| Ranah | Asalnya | Ukuran |
| --- | --- | --- |
| teks film | [FrequencyWords](https://github.com/hermitdave/FrequencyWords), OpenSubtitles 2018, CC BY-SA 4.0 | 55,5 juta kata |
| berita | sampel [Indonesian Newspapers 2018](https://huggingface.co/datasets/indonesian-nlp/id_newspapers_2018), CC BY-SA 4.0 | 38.960 artikel, 11,3 juta kata |
| web | sampel acak [FineWeb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) 2021 sampai 2024, ODC-BY, sesudah spam judi dan konten dewasa dibuang | 6.991 halaman, 3,2 juta kata |

Sebuah kata masuk tabel jika tercatat di sedikitnya dua ranah. Dari 34.797 entri, 27.649 memiliki nilai di atas nol di ketiga kolom dan 7.148 di dua kolom. Angka nol berlaku untuk kolom itu saja. Kata yang tidak masuk tabel diberi keterangan *belum ada data*.

Secara bawaan, `cek_kata.py` memakai rata-rata dua nilai tertinggi. Opsi `--ranah` memakai satu kolom saja. Batas yang dipilih penyusun per sejuta kata adalah 30 untuk *lazim*, 8 untuk *cukup lazim*, dan 1,5 untuk *jarang*. Nilai positif di bawah 1,5 diberi label *sangat jarang*. Angka ini membantu membandingkan sampel. Tidak ada ambang baku yang menentukan apakah sebuah kata layak dipakai.

Sebagai contoh, *gawai* muncul 0, 11, dan 5 kali per sejuta kata. Nilai gabungannya 8. [Berita ANTARA tentang penggunaan gawai](https://www.antaranews.com/berita/4820137/penggunaan-gawai-di-sekitar-anak-berpengaruh-pada-kognitif-anak) memakai “gawai” dan “ponsel”. Periksa benda yang dibahas sebelum mengganti kata. Jika bahan juga menyebut tablet, memakai “ponsel” untuk semuanya akan mempersempit arti.

Yang disimpan di sini hanya hitungan, tanpa teks aslinya. Kalau tabel ini disebarkan, sertakan keterangan sumber dan lisensi CC BY-SA 4.0.

## Perbandingan pemakaian

Perbandingan terdahulu memakai 468 ribu kata ulasan dan cuitan dari [IndoNLU](https://github.com/IndoNLP/indonlu). Untuk audit kali ini, dua sampel tambahan dihitung terpisah dari tabel frekuensi.

| Sampel | Kata yang ditemukan | Dampak pada penyuntingan |
| --- | --- | --- |
| [Korpus Instagram Fasilkom UI](https://github.com/ir-nlp-csui/parallel-corpus-for-lexical-normalization/tree/9b8aacbaa8c0ce41401d049f32e5603c104f8367), 65.708 kata | *bisa* 282, *dapat* 29, *punya* 124, *memiliki* 4 | Untuk obrolan, pertimbangkan “bisa” dan “punya” jika maknanya cocok. |
| [Antarmuka Firefox](https://github.com/mozilla-l10n/firefox-l10n/tree/c3eb3e0226a9e493366cee138e4ad73f6d7d6aca/id/browser/browser), 8.701 kata | *bisa* 7, *dapat* 58, *peramban* 21, *browser* 1, *surel* 10, *email* 3 | Dalam petunjuk aplikasi, ikuti label yang dilihat pengguna. [Bantuan Akun Google](https://support.google.com/accounts/answer/6316959?hl=id) memakai “alamat email”. |

Untuk Instagram, hitung bagian asli dari 4.909 pasangan berisi teks yang terbaca di `parralel-corpus.txt`. Untuk Firefox, gunakan berkas `.ftl` di `id/browser/browser/` bernama `browser`, `aboutLogins`, `downloads`, `accounts`, `aboutNetError`, `appmenu`, `menubar`, `browserContext`, `places`, dan `preferences/preferences`. Abaikan komentar, nama entri, tag, dan variabel sebisa mungkin. Ubah teks menjadi huruf kecil lalu hitung setiap kecocokan dengan pola `[a-z]+(?:-[a-z]+)*`.

Bandingkan kata di dalam sampel yang sama. Kedua sampel berbeda ukuran, belum mencakup keragaman daerah, dan hitungan ini tidak membedakan arti kata. Contohnya, “dapat bantuan” dan “dapat memilih” ikut dihitung sebagai *dapat*. Sebagian sintaks antarmuka juga bisa tersisa. Gunakan hasilnya untuk menyusun pertanyaan saat menyunting, lalu periksa kalimat dan proyeknya.

## Proyek sejenis

Repo ini terbantu oleh proyek yang lebih dulu ada. Isinya tidak disalin.

- [nothinx/naskah-id](https://github.com/nothinx/naskah-id), pembanding untuk tulisan ilmiah dan kaitan klaim dengan bukti.
- [ajipurn/bahasa-indonesia-skill](https://github.com/ajipurn/bahasa-indonesia-skill), pembanding untuk sapaan, ragam tutur, dan istilah teknis.
- [fathurwithyou/indonesia-eyd-writing-skill](https://github.com/fathurwithyou/indonesia-eyd-writing-skill), pembanding untuk pemeriksaan ejaan.
- [alvinindra/bahasa-skills](https://github.com/alvinindra/bahasa-skills), [Adamfatur/lugas](https://github.com/Adamfatur/lugas), dan [m-ridha/indonesian-linguist](https://github.com/m-ridha/indonesian-linguist), pembanding saat menyusun panduan umum ini.
- Elang02/penulisan-indonesia-skills, yang mengilhami pemeriksaan pola kalimat dan uji kasus. Repo itu sudah tidak bisa dibuka per 22 Desember 2026.

## Batasnya

- Teks film mencakup terjemahan. Sampel berita berasal dari 2016 sampai 2018. Istilah yang belakangan populer bisa tampak lebih jarang.
- Pembanding tulisan mesin adalah berita buatan ChatGPT tahun 2023. Untuk model yang lebih baru dasarnya 36 tulisan uji, jadi masih pengamatan.
- Sebagian besar baris di tabel tiruan bahasa Inggris dinilai dari pemakaian, belum dihitung. *Di mana*, *yang mana*, *daripada*, jamak ganda, dan *oleh* dengan kata ganti punya rujukan resmi.
- Sebagian daftar ejaan belum diperiksa satu per satu di KBBI. Untuk pekerjaan yang mensyaratkan verifikasi bentuk baku, cek kembali entri terkait dan perhatikan makna yang dimaksud.
- Teks asli "Bahasa Jurnalistik Indonesia" karya Goenawan Mohamad, sepuluh pedoman Rosihan Anwar, dan Tata Bahasa Baku edisi keempat tidak ditemukan dalam bentuk terbuka, jadi tidak dipakai sebagai dasar.

Pedoman ejaan tidak menentukan sapaan yang cocok, dan kamus tidak menentukan kata yang enak didengar. Pisahkan kaidah dari pilihan gaya saat menjelaskan perubahan kepada pengguna.
