# Daftar task Malang Tani (dari desain)

Turunan dari `4-papan-alur.html` (layar W1–W12, A1–A8) dan `5-responsif.html` (R1–R6).
Hanya daftar kerja. Belum ada kode yang diubah. Urutan: keputusan → web toko (FE) → backend (BE) → CMS → uji.
Ukuran: S = beberapa jam, M = 1–2 hari, L = lebih dari 2 hari.

Tujuan toko: orang mengenal produk dan fungsinya, lalu bertanya atau memesan lewat WhatsApp. Pengunjung tanpa login. Pesanan disimpan ke CMS, lalu WhatsApp dibuka berisi ringkasan.

## Fase 0. Keputusan owner

Semua dijawab 17 Des 2026. Sisa yang masih terbuka hanya detail Cloudflare R2 (K5), lihat Fase 0b.

| ID | Keputusan | Jawaban | Dampak |
|---|---|---|---|
| K1 | Menjual Alat Pertanian? | **Tidak.** Jadi 3 kategori: Benih, Pupuk, Pestisida. | Desain sudah diubah. Data lokal masih memuatnya, lihat B7. |
| K2 | Ongkir | **Dihitung manual lewat chat.** Total di web "belum ongkir". | Tulisan "Ongkir dihitung admin lewat WhatsApp" di keranjang. Tidak ada fitur baru. |
| K3 | Kapan stok berkurang | **Saat pesanan dibuat** (seperti sekarang). | Pesanan yang dibatalkan harus mengembalikan stok, lihat B3. Pengunjung iseng masih bisa menghabiskan stok, jadi S3 penting. Risiko diterima: pesanan iseng berstatus Menunggu menahan stok sampai dibatalkan admin (belum ada kedaluwarsa otomatis). |
| K4 | Nomor WhatsApp toko, alamat, jam buka, cerita singkat | **Diisi lewat CMS** (Pengaturan toko, A8). FE membacanya dari BE, jadi perlu integrasi. | Tidak ada nomor tertulis di kode FE. Lihat B1, C3, F15. Sebelum diisi, tombol WA disembunyikan. |
| K5 | Penyimpanan foto produk | **Cloudflare R2** (kompatibel S3), untuk dev dan production. Sementara tetap ilustrasi. | Diriset dulu di Fase 0b, lalu B8. |
| K6 | Nama tombol checkout | **"Pesan via WhatsApp"** (sekarang "Checkout via Pesanan"). | F9, F10. Desain W4 sudah memakai teks ini. |

## Fase 0b. Riset Cloudflare R2 (dev dan production)

Task riset (RS1–RS11) ada di file terpisah: [`2026-12-17-task-riset-r2.md`](../riset/2026-12-17-task-riset-r2.md). Pelaksana: developer. Bahan acuan: [`2026-12-17-referensi-r2-di-mocca.md`](../referensi/2026-12-17-referensi-r2-di-mocca.md).
Hasil riset (RS11) menahan B8 dan C4.

## Fase 1. Fondasi dan keamanan (sebelum web dibuka ke umum)

Repo FE, BE, dan CMS sekarang publik. Hal-hal ini sudah diketahui dan ditunda sebelumnya.

| ID | Task | Selesai bila | Ukuran |
|---|---|---|---|
| S1 | Hapus kata sandi admin bawaan dari seed, dan dari tulisan di halaman login CMS (`app/login/page.tsx`). | Tidak ada kata sandi tertulis di repo atau di layar. Admin dibuat dari variabel lingkungan. | S |
| S2 | Hapus nilai cadangan `JWT_SECRET` yang tertulis di `auth.module.ts`. | Server menolak jalan bila `JWT_SECRET` kosong. | S |
| S3 | Batasi laju (rate limit) pembuatan pesanan, dan validasi isian (nama, nomor WA, alamat). Pengunjung tanpa login tidak boleh bisa menghabiskan stok. | Permintaan beruntun ditolak. Isian kosong atau salah format ditolak. | M |
| S4 | Matikan `synchronize: true` untuk produksi dan siapkan migrasi. | Skema DB berubah lewat migrasi, bukan otomatis. | M |
| S5 | Tentukan alamat dengar BE (sekarang 0.0.0.0) dan CORS untuk domain asli. | Hanya domain FE dan CMS yang diizinkan. | S |

## Fase 2. Web toko (FE), fondasi lalu halaman

Acuan visual: `5-responsif.html`. Tailwind dan warna `leaf` yang ada dipertahankan.

| ID | Task | Layar | Selesai bila | Ukuran | Butuh |
|---|---|---|---|---|---|
| F1 | Header baru: menu Beranda / Produk / Tentang, ikon keranjang dengan jumlah barang (jumlah total qty), tombol Tanya via WA. HP: tombol ☰ membuka daftar menu. | R1, R6 | Muat di 375 px tanpa terpotong. Ikon keranjang selalu terlihat. Area sentuh ≥ 44 px. | M | |
| F2 | Footer: alamat dan jam buka dari pengaturan toko, bukan teks contoh. | semua | Tidak ada teks "Jl. Pertanian No. 1". | S | F15 |
| F3 | `lib/wa.ts`: menyusun tautan `wa.me` dari nomor toko dan pesan (pertanyaan produk, ringkasan pesanan). | W3, W4, W8 | Pesan berisi nama barang, jumlah, total, dan alamat. Nomor kosong menyembunyikan tombol WA. | S | F15 |
| F4 | Beranda: banner, 3 kategori dari data, produk pilihan, ajakan WA. Teks banner tanpa kata "alat". | W1 | Kategori 3 kolom di semua ukuran (di HP tanpa keterangan). Produk 4 / 3 / 2 kolom. | M | B7 |
| F5 | Kartu produk: ilustrasi atau foto, kategori, nama, fungsi singkat, stok, harga, tombol +. | W1–W3 | Tinggi nama seragam. Tombol + 44 px di HP. | S | |
| F6 | Daftar produk: kolom cari, chip kategori (satu baris; bisa digeser bila kategori bertambah), keadaan kosong. | W2, W6 | Cari mencari nama produk. Filter kategori tetap lewat `?category=`. | M | |
| F7 | Detail produk: gambar, harga, stok, Fungsinya, Produk serupa. HP: bar "+ Keranjang / Tanya via WA" menempel di bawah layar. | W3, W7 | Stok 0 menampilkan "Stok habis" dan "Tanya kapan tersedia". | M | B2 untuk bagian baru |
| F8 | Detail produk: bagian Cocok untuk, Dosis dan cara pakai, Kandungan dan izin. Tampil hanya bila datanya terisi. | W3 | Tidak ada bagian kosong. | S | B2 |
| F9 | Keranjang dan form pemesan (Nama, No. WhatsApp, Alamat Kirim). Pesan error merah di dalam form, termasuk "Stok … tidak cukup". Total belum termasuk ongkir, dengan tulisan "Ongkir dihitung admin lewat WhatsApp". | W4, W10, W11 | Gagal simpan tidak menghapus isian. | M | K6 |
| F10 | Checkout: simpan pesanan ke BE, lalu buka WhatsApp berisi ringkasan. Bila simpan gagal, tampilkan error dan jangan buka WA. | W4, W8, W12 | Pesanan muncul di CMS sebelum WA terbuka. | M | F3, S3 |
| F11 | Layar "Pesanan Berhasil Dikirim": tombol Buka WhatsApp dan Lanjut Belanja. HP: tombol ditumpuk. | W8 | Keranjang dikosongkan setelah berhasil. | S | |
| F12 | Halaman Tentang: cerita singkat, alamat, jam buka, tombol Chat toko. | W5 | Isi diambil dari pengaturan toko. | M | F15 |
| F13 | Halaman 404 dan keranjang kosong disesuaikan gayanya. | W9, W10 | Teks mengikuti yang sudah ada. | S | |
| F14 | Uji responsif 375 / 768 / 1280 px untuk semua halaman. | R1–R6 | Tidak ada geser ke samping. | M | semua F |
| F15 | Integrasi pengaturan toko: FE membaca nomor WA, alamat, jam buka, dan cerita dari BE (diisi lewat CMS, A8). Dipakai F2, F3, F12. Bila belum diisi atau BE tidak terjangkau, tombol WA disembunyikan dan footer memakai teks cadangan. | W5, footer, semua tombol WA | Mengubah nomor di CMS langsung mengubah tautan WA di web tanpa deploy ulang FE. Tidak ada nomor di kode FE. | M | B1, C3 |

## Fase 3. Backend (BE)

| ID | Task | Selesai bila | Ukuran | Butuh |
|---|---|---|---|---|
| B1 | Pengaturan toko: simpan dan baca nomor WA, alamat, jam buka, cerita. Baca terbuka untuk web, ubah hanya admin. Format nomor WA divalidasi (angka dengan kode negara). | FE dan CMS membaca dari satu sumber. | M | |
| B2 | Kolom produk baru: Cocok untuk, Dosis dan cara pakai, Kandungan, No. pendaftaran, dan alamat foto. Semua boleh kosong. | Produk lama tetap jalan tanpa kolom baru. | M | |
| B3 | Stok tetap berkurang saat pesanan dibuat (K3), dalam satu transaksi dengan pembuatan pesanan. Pesanan yang dibatalkan mengembalikan stok satu kali saja (sekarang tidak). Aturan perpindahan status ditetapkan (mis. Selesai tidak bisa dibatalkan). | Uji: buat pesanan lalu batalkan, stok kembali. Batal dua kali, stok tidak bertambah dua kali. Dua pesanan bersamaan tidak melewati stok. | M | |
| B4 | Ubah status pesanan: Menunggu → Diproses → Selesai, atau Batal. Pendapatan di dashboard menghitung status Selesai. | Pesanan bisa ditandai selesai dari CMS. | S | |
| B5 | Ambil satu pesanan lengkap (barang, kontak, alamat) untuk layar detail. | Satu panggilan mengembalikan semua isi A4. | S | |
| B6 | Edit kategori (sekarang hanya baca, tambah, hapus). | Nama dan keterangan kategori bisa diubah. | S | opsional |
| B7 | Hapus kategori Alat Pertanian dan 3 produknya (Cangkul Baja Malang, Sprayer Manual 16 Liter, Sabit Baja Nanas) dari seed dan database. Cek dulu apakah ada pesanan lama yang memuat produk itu; bila ada, nonaktifkan atau sembunyikan produknya, jangan dihapus. | Seed menghasilkan 3 kategori dan 9 produk. Pesanan lama tidak rusak. | S | K1 |
| B8 | Penyimpanan foto di Cloudflare R2 (acuan: hasil riset RS11 di `riset/`): bucket dev dan production, kunci akses hanya di variabel lingkungan, endpoint unggah (khusus admin), alamat foto disimpan di produk. | Admin mengunggah foto, web menampilkannya. Kunci tidak ada di repo. Hanya gambar (jpg, png, webp) dengan batas ukuran; nama berkas dibuat server. | M | RS11 |

## Fase 4. CMS (admin)

| ID | Task | Layar | Selesai bila | Ukuran | Butuh |
|---|---|---|---|---|---|
| C1 | Daftar pesanan: kolom Ubah Status (menu pilihan) dan tautan Lihat. | A3 | Status berubah dari daftar. | S | B4 |
| C2 | Detail pesanan: barang, total, kontak, alamat, tombol Konfirmasi, Tandai selesai, Batalkan, Chat pembeli (tautan wa.me). | A4 | Semua aksi berfungsi. | M | B3, B4, B5 |
| C3 | Halaman Pengaturan toko: nomor WA, alamat, jam buka, cerita. | A8 | Perubahan langsung terlihat di web dan footer. | M | B1 |
| C4 | Form produk: tambah isian Cocok untuk, Dosis, Kandungan, No. pendaftaran, dan unggah foto ke R2. Slug dan Emoji tetap ada. | A6 | Simpan dan ubah produk lama tetap lancar. | M | B2, B8 |
| C5 | Daftar produk: filter kategori dan pencarian tetap ada, Hapus dengan konfirmasi. | A5 | Tidak ada fitur lama yang hilang. | S | |
| C6 | Kategori: tombol Hapus tetap, Edit bila B6 dikerjakan. | A7 | | S | B6 |
| C7 | Menu samping menambah Pengaturan. Tombol Keluar tetap ada. | A1–A8 | | S | C3 |

## Fase 5. Uji dan rilis

| ID | Task | Selesai bila |
|---|---|---|
| Q1 | Satu pesanan uji dari web ke CMS, lalu cek tautan WA dengan nomor contoh. Hapus nomor contoh sesudahnya. | Pesanan tampil di CMS, tautan WA benar. |
| Q2 | Uji aturan stok: pesan, batalkan, selesai. | Stok sesuai K3. |
| Q3 | Uji tampilan 375 / 768 / 1280 px di browser, termasuk menu ☰ dan bar bawah halaman detail. | Cocok dengan `5-responsif.html`. |
| Q4 | Periksa ulang fase 1 (keamanan) sebelum domain dibuka. | S1–S5 selesai. |
| Q5 | Catat hasil dan keputusan di dokumentasi proyek. | README dan catatan diperbarui. |

## Urutan yang disarankan

1. Riset R2 (RS1–RS11); hasilnya menahan B8 dan C4. Nomor WA, alamat, dan jam buka diisi lewat CMS setelah C3 dan F15 jadi.
2. Fase 1 berjalan paralel dengan F1–F6 (tidak saling bergantung).
3. B7 lebih dulu (data bersih), lalu B1–B2 sebelum F2, F8, F12, C3, C4. B8 sebelum C4.
4. F15 setelah B1 dan C3, lalu F2, F3, F12. F9–F11 setelah S3 dan F3.
5. Fase 4 menyusul setelah BE-nya siap.

## Di luar cakupan sekarang

Pembayaran online, akun pembeli, fitur chat di dalam situs, ongkir otomatis, notifikasi. Semua belum diminta.
