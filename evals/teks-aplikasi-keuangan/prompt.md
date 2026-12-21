---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Tulis teks antarmuka aplikasi pencatat keuangan pribadi. Kembalikan dalam JSON dengan kunci yang sama:
{"riwayat_kosong_judul":"","riwayat_kosong_isi":"","gagal_simpan":"","konfirmasi_hapus_judul":"","konfirmasi_hapus_isi":"","tombol_hapus":"","tombol_batal":"","notif_tagihan":""}
Keterangan: riwayat kosong = pengguna belum mencatat transaksi apa pun. Gagal simpan = penyebabnya belum diketahui, data yang sudah diketik masih ada di layar, dan ada tombol Coba lagi. Konfirmasi hapus = menghapus satu catatan transaksi, tidak bisa dikembalikan. Notif tagihan = mengingatkan tagihan {nama_tagihan} jatuh tempo {tanggal}, pakai variabel itu persis.
