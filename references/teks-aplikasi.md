# Teks aplikasi

Pengguna membaca sambil mengerjakan sesuatu. Beri tahu apa yang terjadi, lalu apa yang bisa ia lakukan.

## Sebelum menulis

- Cari tahu keadaan layarnya: apa yang baru dilakukan pengguna, apa yang masih ada, dan tombol apa yang tersedia.
- Ikuti sapaan dan istilah yang sudah dipakai aplikasi itu. Kalau belum ada, lepaskan sapaannya. "Pengaturan bisa diubah kapan saja" berlaku untuk siapa pun.
- Pisahkan keterangan untuk penulis dari teks untuk pengguna. "Pengguna baru saja mendaftar" adalah keterangan. Yang dibaca pengguna: "Akunmu sudah jadi."
- Jangan menyalin bunyi keterangannya. "Selama mode hemat menyala, foto tidak dimuat" enak dibaca pengembang. Untuk pengguna: "Foto tidak ditampilkan supaya hemat kuota. Matikan mode hemat untuk melihatnya."

## Per unsur

| Unsur | Bentuknya | Contoh |
| --- | --- | --- |
| Tombol | satu kata kerja dasar, ditambah objek kalau perlu | Simpan, Kirim, Coba lagi, Hapus foto |
| Sedang berjalan | "Sedang" atau "Me-" + kerja | Menyimpan perubahan... |
| Berhasil | hasilnya | Perubahan tersimpan |
| Gagal | apa yang belum terjadi, apa yang aman, langkah berikutnya | Foto belum terkirim. Fotonya masih ada di sini, tinggal ketuk Kirim ulang. |
| Layar kosong | apa yang akan muncul di sini, dan cara memulainya | Belum ada alamat. Alamat yang disimpan akan muncul di sini. |
| Konfirmasi | tindakannya sebagai pertanyaan, akibatnya sebagai kalimat | Hapus foto ini? Foto yang dihapus tidak bisa dikembalikan. |
| Notifikasi | yang paling perlu diketahui di depan | Besok jadwal imunisasi {nama_anak}, pukul {jam}. |
| Label isian | kata benda yang dikenal | Nama lengkap, Nomor HP |
| Petunjuk isian | syaratnya, sebelum salah | Minimal 8 karakter |

- **Bedakan kosong dari gagal dimuat.** "Belum ada laporan" menyatakan memang tidak ada. Kalau gagal dimuat, tulis "Daftar laporan belum bisa dimuat."
- **Jangan menebak penyebab.** Tanpa bukti, jangan menyalahkan koneksi pengguna.
- **Jangan menjanjikan** data aman atau pesan terkirim otomatis kalau perilaku aplikasinya tidak begitu.
- **Tetap tenang** di galat, tagihan, keamanan, dan penghapusan data. Tanpa "Ups", tanpa bercanda.
- **"Klik" untuk tetikus, "ketuk" untuk layar sentuh.** Kalau tombolnya sudah jelas, tidak perlu keduanya.
- **Hindari "klik saja" dan "mudah sekali".** Orang yang sedang kesulitan akan merasa bersalah.

## Istilah yang lazim

| Pakai | Untuk |
| --- | --- |
| Masuk, Keluar, Daftar | login, logout, sign up |
| Kata sandi, Lupa kata sandi? | password |
| Unduh, Unggah, Bagikan, Salin | download, upload, share, copy |
| Simpan, Batal, Hapus, Ubah | save, cancel, delete, edit |
| Lanjutkan, Berikutnya, Kembali, Selesai | continue, next, back, done |
| Pengaturan, Beranda, Cari, Bantuan | settings, home, search, help |
| Pemberitahuan atau Notifikasi | notification |
| Coba lagi | retry |
| Selengkapnya | learn more, read more |

Tidak ada standar nasional untuk pilihan ini. Yang penting satu istilah dipakai di seluruh aplikasi. Jangan mengganti "Simpan" dengan sinonim demi variasi.

## Variabel dan format

- Pertahankan nama variabel, tanda kurung, dan jumlah kemunculannya: `{jumlah}`, `%s`, `{{nama}}`.
- Susun kalimat yang tetap benar untuk nol, satu, dan banyak. Bahasa Indonesia tidak butuh bentuk jamak: "{jumlah} berkas" cukup.
- Taruh variabel di tempat yang aman untuk nama panjang. "Paket dari {nama_toko} sedang diantar" lebih aman daripada nama di tengah kalimat bertingkat.
- Dalam JSON atau berkas terjemahan, yang disunting hanya nilainya. Kunci, ID, kode status, dan jalur dibiarkan.
- Huruf kapital: pilih kapital di awal saja ("Coba lagi") atau di tiap kata, lalu seragamkan. Aplikasi besar umumnya memakai kapital di awal saja.
- Angka: Rp10.000, 1.250, 3,5. Waktu: pukul 09.00. Tanggal: 17 Agustus 2026.
