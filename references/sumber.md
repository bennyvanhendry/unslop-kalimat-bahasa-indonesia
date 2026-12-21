# Sumber dan cara mengukurnya

Diakses 22 Desember 2026. Contoh, tabel, dan alat dalam repo ini disusun sendiri. Tidak ada salinan kamus atau buku.

## Kaidah dan anjuran

| Rujukan | Dipakai untuk |
| --- | --- |
| [EYD Edisi V](https://ejaan.kemendikdasmen.go.id/eyd/) (Badan Bahasa, 2022) | ejaan, tanda baca, huruf kapital judul, angka |
| [KBBI VI Daring](https://kbbi.kemendikdasmen.go.id/) | bentuk baku dan makna |
| [Mustakim, *Bentuk dan Pilihan Kata*](http://repositori.kemendikdasmen.go.id/32802/) (Badan Bahasa, 2019) | kelaziman sebagai syarat memilih kata, kehematan |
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
| percakapan | [FrequencyWords](https://github.com/hermitdave/FrequencyWords), OpenSubtitles 2018, CC BY-SA 4.0 | 55,5 juta kata |
| berita | sampel [Indonesian Newspapers 2018](https://huggingface.co/datasets/indonesian-nlp/id_newspapers_2018), CC BY-SA 4.0 | 38.960 artikel, 11,3 juta kata |
| web | sampel acak [FineWeb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) 2021 sampai 2024, ODC-BY, sesudah spam judi dan konten dewasa dibuang | 6.991 halaman, 3,2 juta kata |

Sebuah kata masuk kalau muncul di sedikitnya dua ranah. Labelnya memakai rata-rata dua ranah tertinggi: *lazim* 30 ke atas, *cukup lazim* 8 ke atas, *jarang* 1,5 ke atas. Perbandingan ragam santai memakai 468 ribu kata ulasan dan cuitan dari [IndoNLU](https://github.com/IndoNLP/indonlu).

Yang disimpan di sini hanya hitungan, tanpa teks aslinya. Kalau tabel ini disebarkan, sertakan keterangan sumber dan lisensi CC BY-SA 4.0.

## Proyek sejenis

Repo ini terbantu oleh proyek yang lebih dulu ada. Isinya tidak disalin.

- [nothinx/naskah-id](https://github.com/nothinx/naskah-id), pembanding untuk tulisan ilmiah dan kaitan klaim dengan bukti.
- [ajipurn/bahasa-indonesia-skill](https://github.com/ajipurn/bahasa-indonesia-skill), pembanding untuk sapaan, ragam tutur, dan istilah teknis.
- [fathurwithyou/indonesia-eyd-writing-skill](https://github.com/fathurwithyou/indonesia-eyd-writing-skill), pembanding untuk pemeriksaan ejaan.
- [alvinindra/bahasa-skills](https://github.com/alvinindra/bahasa-skills), [Adamfatur/lugas](https://github.com/Adamfatur/lugas), dan [m-ridha/indonesian-linguist](https://github.com/m-ridha/indonesian-linguist), pembanding saat menyusun panduan umum ini.
- Elang02/penulisan-indonesia-skills, yang mengilhami pemeriksaan pola kalimat dan uji kasus. Repo itu sudah tidak bisa dibuka per 22 Desember 2026.

## Batasnya

- Percakapannya berasal dari teks film, yang sebagian besar terjemahan. Beritanya 2016 sampai 2018. Kata yang baru naik bisa tampak lebih jarang.
- Pembanding tulisan mesin adalah berita buatan ChatGPT tahun 2023. Untuk model yang lebih baru dasarnya 36 tulisan uji, jadi masih pengamatan.
- Sebagian besar baris di tabel tiruan bahasa Inggris dinilai dari pemakaian, belum dihitung. *Di mana*, *yang mana*, *daripada*, jamak ganda, dan *oleh* dengan kata ganti punya rujukan resmi.
- Tiga puluh tiga bentuk tidak baku dicek satu per satu di KBBI. Sekitar selusin sisanya, misalnya *mesjid*, *survey*, dan *propinsi*, belum sempat dicek karena batas pencarian harian.
- Teks asli "Bahasa Jurnalistik Indonesia" karya Goenawan Mohamad, sepuluh pedoman Rosihan Anwar, dan Tata Bahasa Baku edisi keempat tidak ditemukan dalam bentuk terbuka, jadi tidak dipakai sebagai dasar.

Pedoman ejaan tidak menentukan sapaan yang cocok, dan kamus tidak menentukan kata yang enak didengar. Pisahkan kaidah dari pilihan gaya saat menjelaskan perubahan kepada pengguna.
