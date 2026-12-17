# Task riset Cloudflare R2 (dev dan production)

Dibuat 2026-12-17. Bagian dari daftar task utama: [`2026-12-17-task-malang-tani.md`](../task/2026-12-17-task-malang-tani.md) (keputusan K5; hasil riset ini menahan B8 dan C4).
File ini hanya berisi **task riset**. Hasil riset ditulis ke file terpisah di folder ini (RS11), bahan bacaan di folder `referensi/`.

**Pelaksana: developer**, bukan owner. Owner hanya menyetujui hasil akhir (RS11) dan menyiapkan akses akun Cloudflare bila diminta. Hanya owner yang bisa memasukkan kartu pembayaran saat R2 diaktifkan (RS1); developer meminta itu lebih dulu supaya tidak terhenti.
Tujuan: tahu persis cara memakai R2 untuk foto produk sebelum B8 dan C4 dikerjakan. Hanya riset dan uji lewat dasbor atau alat baris perintah. Tidak ada kode aplikasi yang ditulis.

**Mulai dari bahan acuan:** [`2026-12-17-referensi-r2-di-mocca.md`](../referensi/2026-12-17-referensi-r2-di-mocca.md). Mocca sudah memakai R2 untuk backup (dev dan production terpisah, presigned URL, token per bucket). Developer tidak mulai dari nol: cukup memverifikasi yang sudah ada di Mocca, lalu meriset bagian yang belum (foto publik, CORS browser, ukuran gambar, hapus foto yatim, dev lokal, NestJS).

Semua angka (batas gratis, harga, batas ukuran) diambil dari dokumentasi Cloudflare terbaru saat riset dan dicatat bersama tanggalnya. Angka di dokumen Mocca bisa sudah berubah.

Kolom "Dari Mocca" menunjukkan seberapa jauh acuan menjawabnya: **sudah** (cukup diverifikasi), **sebagian**, atau **belum** (riset sungguhan).

| ID | Riset | Pertanyaan yang harus terjawab | Dari Mocca | Hasil | Ukuran |
|---|---|---|---|---|---|
| RS1 | Akun dan biaya | Apa yang dibutuhkan untuk mengaktifkan R2 (akun, metode pembayaran)? Berapa batas gratis dan tarif di atasnya (simpan, operasi, keluar data)? Perkiraan biaya untuk toko ini (puluhan sampai ratusan foto, pengunjung kecil). | sebagian (langkah aktivasi dan kartu; angka biaya tidak ada) | Tabel biaya dan perkiraan bulanan. | S |
| RS2 | Bucket dev dan production | Satu akun atau dua? Bucket terpisah untuk dev dan production, penamaannya, pengaturan lokasi atau yurisdiksi, dan siapa yang boleh membuka dasbor. | sebagian (satu bucket per lingkungan, pola nama; yurisdiksi dan akses dasbor belum) | Aturan penamaan dan susunan bucket. | S |
| RS3 | Kunci akses | Jenis token apa yang dipakai BE, izin paling sempit (hanya satu bucket, hanya baca dan tulis objek), dan cara menyimpannya di variabel lingkungan. Kunci dev dan production terpisah. Bagaimana merotasi bila bocor. | sudah (Account token, Object Read & Write, hanya satu bucket, secret sekali tampil) | Daftar izin, nama variabel lingkungan, prosedur rotasi. | S |
| RS4 | Cara foto dibaca publik | Pilihan: alamat bawaan R2 (untuk dev saja?), domain sendiri lewat Cloudflare (production), atau tautan bertanda tangan. Pengaruh ke cache dan kecepatan, dan apakah bucket production boleh publik baca. | belum | Pilihan untuk dev dan untuk production, beserta alasan. | M |
| RS5 | Cara foto diunggah | Lewat BE (CMS kirim ke BE, BE kirim ke R2) atau CMS langsung ke R2 dengan tautan unggah bertanda tangan. Batas ukuran, jenis berkas, dan nama objek. Pengaturan CORS bucket untuk alamat CMS dev dan production. | sebagian (presigned PUT; jebakan Content-Type; CORS belum) | Alur unggah terpilih dan aturan validasinya. | M |
| RS6 | Pustaka dan kekhasan R2 | Pustaka S3 mana yang cocok untuk NestJS. Pengaturan apa yang beda dari S3 biasa (alamat endpoint, wilayah, gaya alamat). Fitur S3 yang belum didukung R2 dan berpengaruh ke kita. | sebagian (pengaturan endpoint, wilayah auto, gaya path; pustaka NestJS belum) | Daftar pengaturan dan batasan. | S |
| RS7 | Ukuran gambar | Foto kartu produk, detail, dan thumbnail: diubah ukurannya saat unggah di BE, memakai layanan gambar Cloudflare, atau tidak sama sekali. Biaya dan kerumitannya. | belum | Rekomendasi satu pendekatan. | M |
| RS8 | Pembersihan dan cadangan | Foto yang tidak terpakai (produk dihapus atau foto diganti): dihapus kapan dan oleh siapa. Aturan siklus hidup objek, versi, dan perlindungan dari hapus tidak sengaja. Apakah perlu cadangan. | sebagian (hapus baris dulu baru objek; aturan foto belum) | Aturan pembersihan dan keputusan cadangan. | S |
| RS9 | Dev lokal | Apakah dev memakai bucket R2 nyata, atau tiruan lokal yang kompatibel S3. Cara agar uji dev tidak pernah menyentuh bucket production. | belum | Cara kerja dev yang disepakati. | S |
| RS10 | Uji coba tanpa kode | Di bucket dev: unggah satu gambar, baca lewat alamat publik, coba CORS dari alamat CMS dev, coba kunci dengan izin sempit, hapus gambar. Ulangi pengecekan penting di bucket production dengan berkas uji lalu hapus. | belum (hanya jebakan umum, tidak ada cara uji) | Catatan uji dengan hasil tiap langkah. | M |
| RS11 | Laporan dan keputusan | Satu dokumen `riset/AAAA-MM-DD-hasil-riset-r2.md` (tanggal selesai riset): ringkasan, pilihan dev dan production, biaya, langkah penyiapan berurutan, risiko, dan sumber dengan tanggal. Menjadi acuan B8 dan C4. | - | Dokumen disetujui owner. | S |

Urutan: RS1–RS3 lebih dulu (banyak yang tinggal diverifikasi), lalu RS4–RS9 (bisa paralel), RS10 setelahnya, RS11 terakhir.
