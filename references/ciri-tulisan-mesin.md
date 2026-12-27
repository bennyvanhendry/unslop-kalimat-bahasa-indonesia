# Ciri tulisan mesin

Gunakan daftar ini untuk menilai kejelasan naskah. Pola bahasa tidak bisa memastikan siapa penulisnya. [Penelitian detektor AI](https://arxiv.org/abs/2304.02819) menemukan banyak kekeliruan pada esai berbahasa Inggris karya penutur bahasa kedua. Hasil itu tidak mengukur tulisan berbahasa Indonesia.

Isi: [Angkanya](#angkanya) · [Pola susunan](#pola-susunan) · [Kata yang patut dicurigai](#kata-yang-patut-dicurigai) · [Yang bukan ciri mesin](#yang-bukan-ciri-mesin) · [Memperbaiki tanpa membuat pola baru](#memperbaiki-tanpa-membuat-pola-baru)

## Angkanya

Angka per sejuta kata ini berasal dari penghitungan terdahulu atas 3.000 pasang berita berjudul sama dalam [sampel M4](https://github.com/mbzuai-nlp/M4). Dalam tiap pasangan, satu berita ditulis wartawan dan satu lagi dibuat oleh ChatGPT pada 2023.

| Lebih sering di mesin | Mesin | Manusia | Lebih sering di manusia | Mesin | Manusia |
| --- | --- | --- | --- | --- | --- |
| ini menunjukkan bahwa | 128 | 6 | makin | 20 | 514 |
| diharapkan dapat | 402 | 27 | bikin | 9 | 320 |
| sangat penting | 435 | 42 | cuma | 8 | 167 |
| oleh karena itu | 772 | 82 | kalau | 125 | 1.143 |
| mengatakan bahwa | 1.086 | 141 | soal | 99 | 743 |
| semoga | 686 | 104 | jadi | 249 | 1.575 |
| hal ini | 2.010 | 388 | tapi | 334 | 1.171 |
| memberikan | 3.240 | 750 | punya | 145 | 551 |
| dapat | 4.599 | 1.358 | malah | 43 | 117 |
| tidak hanya | 664 | 180 | tidak ada | 351 | 662 |

Bedanya juga ada pada isi. Kalimat yang memuat angka: 185 dari 1.000 di teks mesin, 316 di teks manusia. Tulisan yang ditutup dengan harapan atau ajakan: 38% banding 3%. Tulisan mesin lebih umum, lebih resmi, dan panjang kalimatnya lebih seragam.

Pola di bawah ini juga terlihat pada sebagian dari 36 tulisan uji tahun 2026. Sampelnya terlalu kecil untuk menyimpulkan kebiasaan semua model, penulis, atau jenis tulisan.

## Pola susunan

| Pola | Contoh | Kenapa mengganggu | Gantinya | Wajar kalau |
| --- | --- | --- | --- | --- |
| Membantah yang tidak dikatakan siapa pun | "Kamu bukan malas masak. Kamu cuma belum ketemu resepnya." | Pembaca tidak pernah mengira begitu | Sebut langsung isinya | Meluruskan salah kaprah yang memang beredar |
| Rincian selalu tiga | "niat, waktu, dan konsistensi" | Yang ketiga sering ditambahkan supaya pas | Sebanyak yang ada di bahan | Bahannya memang tiga |
| Kalimat pengumuman | "Di tulisan ini kita bahas satu per satu." | Menunda isi | Hapus | Dokumen panjang yang perlu peta |
| Penutup pepatah | "Dapur bersih, hati pun senang." | Bisa ditempel di tulisan apa saja | Berhenti di butir terakhir | Slogan yang memang diminta |
| Penutup harapan | "Semoga semua pihak dapat bekerja sama." | Tidak ada yang bisa dilakukan pembaca | Tindakan yang jelas, atau berhenti | Doa dan ucapan dalam surat pribadi |
| Ungkapan dukungan | “Kamu tidak sendirian.” | Bisa terasa hambar bila menggantikan jawaban yang ditunggu | Jawab masalah pembaca dan jelaskan bantuan yang tersedia | Penutur memang ingin memberi dukungan |
| Pasangan pendek berulang | "Rencananya hemat. Nyatanya boros." | Iramanya langsung terbaca sebagai rumus | Gabungkan sebagian | Sekali, di tempat yang tepat |
| Pertanyaan yang dijawab sendiri | "Hasilnya? Mengejutkan." | Menahan isi | Tulis hasilnya | Naskah lisan, sesekali |
| Generalisasi | "Hampir semua orang pernah mengalaminya." | Tampak seperti data | Sebut kejadian yang diketahui atau hapus klaimnya | Ada sumbernya |
| Sebab yang diselipkan | "Karena itu, panitia menunda ..." | Bahannya tidak menyebut hubungan itu | Tulis dua fakta tanpa sambungan | Hubungannya disebut di bahan |
| Laporan kepatuhan | "Saya sengaja tidak menyebut angka karena ..." | Pengguna tidak menanyakannya | Hapus | Ada keputusan yang harus diambil pengguna |
| Keterangan tugas ikut tercetak | "Pembacanya orang tua murid" di dalam surat edaran | Itu catatan untuk penulis | Tulis yang berguna bagi pembaca | |

Formatnya juga sering berlebihan: tebal di setiap butir, daftar berpoin untuk hal yang cukup satu kalimat, subjudul tiap dua baris, dan emoji di awal butir.

## Kata yang patut dicurigai

Kata-kata ini tidak salah. Yang perlu ditanya: apa isinya kalau kata itu dihapus?

- **Penilaian tanpa ukuran** seperti “sangat penting” atau “luar biasa” perlu alasan. Jika ada angka, jelaskan besarnya perubahan. Pertahankan makna teknis “signifikan” dalam statistik.
- **Kata program:** meningkatkan, mewujudkan, mengoptimalkan, memastikan, mendorong, upaya, komitmen, sinergi. Sebut tindakannya.
- **Kiasan pinjaman:** lanskap digital, ekosistem, perjalanan, jantung, napas baru, simfoni. Pakai kata harfiahnya.
- **Pembuka:** di era digital, seiring perkembangan zaman, tidak dapat dipungkiri, perlu diketahui bahwa, tahukah kamu.
- **Pasangan sifat** seperti “cepat dan mudah” perlu diperiksa satu per satu. Pertahankan keduanya bila memang berbeda dan ada dasarnya.
- **Sisa obrolan:** tentu, berikut adalah, semoga membantu, jangan ragu untuk menghubungi.

## Yang bukan ciri mesin

- **Bentuk pasif.** “Paketnya sudah dikirim” sesuai jika pembaca menunggu kabar paket.
- **"Merupakan" dan "adalah".** Bedanya tipis, dan dokumen resmi memang memakainya.
- **“Memang”, “masih”, “saja”, “daripada”.** Masing-masing punya fungsi. Menghapus “masih” dari “masih menunggu” bisa menghilangkan penekanan pada lamanya proses.
- **Ejaan yang rapi dan ragam resmi.** Laporan memang seharusnya begitu.
- **Satu "selain itu" atau satu rincian bertiga.** Yang bermasalah adalah pengulangannya.

## Memperbaiki tanpa membuat pola baru

1. Baca kalimatnya dan tanyakan apa yang diberitahukan. Kalau tidak ada, hapus. Paragraf yang memendek itu hasil yang baik.
2. Kalau ada isinya, ucapkan isi itu dengan kata sendiri, lalu tulis.
3. Kalau isinya terlalu umum karena bahannya kurang, minta datanya. Jangan mengisi sendiri.

Menukar kata saja tidak menolong. "Hal ini" yang diganti "ini" di setiap kalimat, atau "diharapkan" yang diganti "semoga", masih pola yang sama.

> **Draf.** Seiring perkembangan zaman, bersepeda memiliki peran yang sangat penting dalam mewujudkan gaya hidup sehat. Hal ini tidak hanya menyehatkan jantung, tetapi juga dapat memberikan kesegaran pikiran. Dinas Perhubungan Kota Kenanga mencatat bahwa terdapat 320 pesepeda per hari di Jalan Merdeka pada bulan Mei, yang mana merupakan penurunan sebesar 12% dibandingkan bulan April.
>
> **Suntingan.** Bersepeda menyehatkan jantung dan bisa menyegarkan pikiran. Pada Mei, Dinas Perhubungan Kota Kenanga mencatat 320 pesepeda per hari di Jalan Merdeka, turun 12% dari April.

Klaim tentang gaya hidup sehat dilepas karena hanya mengulang dua manfaat sesudahnya. Jika diminta menjelaskan perubahan, tunjukkan bagian yang mengulang isi dan mengapa bagian itu dihapus.
