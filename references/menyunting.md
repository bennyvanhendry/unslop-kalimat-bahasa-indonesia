# Menyunting naskah

Berkas ini untuk naskah yang sudah ada: disunting, di-unslop, disederhanakan, atau diaudit.

## Batas pekerjaan

| Permintaan | Yang boleh berubah |
| --- | --- |
| "Perbaiki ejaannya" | ejaan dan tanda baca saja; kata dan urutannya tetap |
| "Rapikan", "biar enak dibaca" | susunan kalimat, pilihan kata |
| "Unslop", "jangan kayak AI" | susunan dan pilihan kata, ditambah pembuangan kalimat kosong |
| "Ringkas", "pendekkan" | panjangnya; fakta yang dibuang disebutkan |
| "Tulis ulang" | susunan gagasan, dengan fakta yang sama |
| "Periksa", "audit" | tidak ada; laporkan temuannya |

Kalimat yang sudah baik dibiarkan. Mengembalikan naskah tanpa perubahan adalah hasil yang sah.

**Harapan umum dan basa-basi bukan fakta.** "Diharapkan semua pihak merasa nyaman" boleh dibuang walaupun pengguna berpesan "faktanya jangan berubah". Yang dijaga adalah pelaku, angka, waktu, syarat, larangan, dan kepastian. Sebutkan pembuangannya dalam satu kalimat.

**Suara penulis dipertahankan.** Sapaan, tingkat santai, dan kebiasaan yang disengaja tetap. Kalau pengguna memberi contoh tulisannya, contoh itu menang atas anjuran gaya di skill ini.

**Yang tidak disunting:** kutipan langsung, pasal hukum, syarat dan ketentuan, nama, istilah yang sudah ditetapkan, kode, dan bentuk salah yang sengaja diuji dalam soal. Kalau ada yang janggal di sana, laporkan.

## Urutan kerja

1. Baca sampai habis. Catat fakta, syarat, dan pengecualiannya.
2. Hapus kalimat yang tidak memberi tahu apa-apa.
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

Berikan naskah jadinya. Tambahkan paling banyak dua kalimat kalau ada fakta yang dibuang, bagian yang mendua, atau data yang kurang. Daftar perubahan diberikan kalau diminta.

Untuk audit, tulis tiap temuan dengan tiga hal: kalimatnya, akibatnya bagi pembaca, dan usulan gantinya. Beri nomor supaya pengguna bisa menyetujui satu per satu. Dahulukan yang mengubah pemahaman, baru soal selera.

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
python3 scripts/periksa.py hasil.md --asal awal.md
python3 scripts/periksa.py caption.txt --ragam santai
python3 scripts/periksa.py judul.txt --judul
```

| Tanda | Artinya |
| --- | --- |
| kosong | kalimat atau frasa yang sering tidak berisi |
| kalke | kemungkinan tiruan bahasa Inggris |
| ulang | frasa yang terlalu sering dalam satu naskah |
| boros | bisa dipendekkan tanpa mengubah arti |
| jarang, ejaan, kaku | pilihan atau bentuk kata |
| irama, penutup | panjang kalimat, pembuka berulang, penutup kosong |
| sapaan | sapaan atau kata ganti bercampur |
| tanda | tanda baca |
| judul, klaim | hanya dengan `--judul` |

Dengan `--asal`, alat ini menampilkan angka, kutipan, tautan, variabel, dan kata batas yang hilang atau muncul. `--ragam resmi` tidak menandai kata resmi. `--kata-jarang` menampilkan kata yang jarang dipakai orang. `--tanpa-cuplikan` tidak mencetak potongan naskah.

Tanda bukan vonis. Alat ini tidak tahu siapa mengirim laporan kepada siapa, dan tidak bisa menilai apakah sebuah kalimat enak dibaca. Kode keluar 0 berarti tidak ada tanda, 1 ada yang perlu dilihat, 2 berkasnya bermasalah.
