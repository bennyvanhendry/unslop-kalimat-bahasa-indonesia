# Teks aplikasi

Pengguna membaca sambil mengerjakan sesuatu. Beri tahu apa yang terjadi, lalu apa yang bisa ia lakukan.

## Sebelum menulis

- Cari tahu keadaan layarnya: apa yang baru dilakukan pengguna, apa yang masih ada, dan tombol apa yang tersedia.
- Bedakan tahap pendaftaran. Jika formulir baru diterima, tulis “Formulir pendaftaran sudah kami terima.” Jika akun sudah aktif, tulis “Akun sudah aktif.”
- Terangkan dampak pengaturan. “Saat mode hemat aktif, foto tidak dimuat.” Tambahkan “Matikan mode hemat untuk melihat foto” jika pengguna memang bisa melakukannya.
- Ikuti istilah dan sapaan yang dipakai aplikasi. Bila belum ada contoh, gunakan kalimat tanpa sapaan, seperti “Pengaturan bisa diubah kapan saja.”

## Per unsur

Periksa apakah contoh berikut sesuai dengan fitur, status, dan akibat tindakan di aplikasi.

| Unsur | Bentuknya | Contoh |
| --- | --- | --- |
| Tombol | tindakan dan objeknya bila perlu | Simpan, Kirim, Coba lagi, Hapus foto |
| Sedang berjalan | tindakan yang masih berlangsung | Menyimpan perubahan... |
| Berhasil | hasilnya | Perubahan tersimpan |
| Gagal | hasil, status data bila diketahui, dan tindakan yang tersedia | Foto belum terkirim. Ketuk Kirim ulang. |
| Layar kosong | apa yang belum ada dan cara memulainya | Belum ada alamat. Pilih Tambah alamat. |
| Konfirmasi | tindakan sebagai pertanyaan dan akibatnya sebagai pernyataan | Hapus foto ini? Foto yang dihapus tidak bisa dikembalikan. |
| Notifikasi | yang paling perlu diketahui di depan | Jadwal imunisasi {nama_anak} besok pukul {jam}. |
| Label isian | kata benda yang dikenal | Nama lengkap, Nomor HP |
| Petunjuk isian | syaratnya, sebelum salah | Minimal 8 karakter |

- **Bedakan kosong dari gagal dimuat.** "Belum ada laporan" menyatakan memang tidak ada. Kalau gagal dimuat, tulis "Daftar laporan belum bisa dimuat."
- **Jangan menebak penyebab.** Tanpa bukti, jangan menyalahkan koneksi pengguna.
- **Jangan menjanjikan** data aman atau pesan terkirim otomatis kalau perilaku aplikasinya tidak begitu.
- **Hindari "klik saja" dan "mudah sekali".** Sebutkan langkah yang bisa dicoba tanpa menilai tingkat kesulitannya.
- **"Klik" untuk tetikus, "ketuk" untuk layar sentuh.** Kalau tombolnya sudah jelas, tidak perlu keduanya.
- **Tetap tenang** saat menjelaskan kegagalan, tagihan, keamanan, dan penghapusan data. Hindari candaan.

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

Ikuti istilah yang dipakai aplikasi untuk tindakan yang sama. Pertahankan "Simpan" jika itu nama tombolnya.

## Variabel dan format

- Pertahankan nama variabel, tanda kurung, dan jumlah kemunculannya, misalnya `{jumlah}`, `%s`, dan `{{nama}}`.
- Uji kalimat dengan jumlah nol, satu, dan banyak. Dalam “{jumlah} berkas”, kata *berkas* tetap sama.
- Uji tampilan dengan nama panjang. Pastikan pengguna tetap bisa membaca status dan tindakan utama jika nama toko memenuhi satu baris.
- Dalam JSON atau berkas terjemahan, yang disunting hanya nilainya. Kunci, ID, kode status, dan jalur dibiarkan.
- Huruf kapital mengikuti gaya aplikasi. Jika belum ada pedoman, gunakan kapital di awal seperti pada "Coba lagi".
- Angka: Rp10.000, 1.250, 3,5. Waktu: pukul 09.00. Tanggal: 17 Agustus 2026.
