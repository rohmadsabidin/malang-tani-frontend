# Desain Malang Tani (web toko + CMS)

Mockup untuk diskusi, belum diterapkan ke kode.

| Berkas | Isi |
|---|---|
| `4-papan-alur.html` | 12 layar web toko + 8 layar CMS beserta alurnya. Buka di browser: seret untuk geser, Ctrl/⌘ + scroll untuk zoom, `0` lihat semua, klik tombol berkotak biru. |
| `4-papan-alur.png` | Papan yang sama dalam satu gambar |
| `5-responsif.html` | Web toko di tiga ukuran (laptop 1280, tablet 768, HP 375) untuk 5 halaman, plus menu HP terbuka. Kontrol sama dengan papan alur; tombol di pojok kanan atas melompat ke tiap baris. |
| `5-responsif.png` | Papan responsif dalam satu gambar |
| `task/2026-12-17-task-malang-tani.md` | Daftar task utama per fase (keputusan, keamanan, web, BE, CMS, uji) turunan dari kedua papan |
| `riset/2026-12-17-task-riset-r2.md` | Task riset Cloudflare R2 untuk developer (dev dan production), RS1–RS11. Hasil riset ditulis di folder yang sama |
| `referensi/2026-12-17-referensi-r2-di-mocca.md` | Cara Mocca memakai Cloudflare R2 (variabel, klien, setup, jebakan), bahan acuan riset |

Nama produk mengikuti data aplikasi lokal; harga dan stok hanya contoh. Kategori Alat Pertanian dan 3 produknya sengaja tidak ada: owner memutuskan tidak menjual (data lokal masih memuatnya, lihat B7 di `task/2026-12-17-task-malang-tani.md`). Teks dalam [kurung siku] menunggu data asli.
Belum ada di aplikasi: semua tombol dan layar WhatsApp (checkout sekarang bertuliskan "Checkout via Pesanan"), menu dan halaman Tentang, detail pesanan, pengaturan toko, serta kolom bertanda "(baru)". Kalimat singkat di kartu produk diambil dari deskripsi produk.

Ubah desain: edit `src/mt_flow.py`, lalu `python3 src/mt_flow.py` (memperbarui HTML; PNG dibuat terpisah lewat screenshot browser).
Bagian yang sengaja berbeda dari aplikasi sekarang (usulan redesain, bukan salinan): remah roti "Beranda / Kategori / nama", "Total (belum ongkir)" dengan tulisan ongkir dihitung admin lewat WhatsApp, empat produk pilihan di beranda (aplikasi: delapan), teks dan tombol banner, serta menu ☰ di HP.
Mengimpor `mt_flow.py` ikut menulis ulang `4-papan-alur.html` (isinya sama).
Versi responsif: edit `src/mt_responsif.py`, lalu `cd src && python3 mt_responsif.py`. Ia memakai warna, ikon, dan data dari `mt_flow.py`, jadi mengubah data di sana ikut mengubah keduanya. Ukuran layar diatur CSS container query (laptop ≥ 1024 px, tablet 640–1023 px, HP < 640 px).

Penamaan: berkas `.md` berawalan tanggal pembuatan (`AAAA-MM-DD-nama.md`), dipisah per jenis: `task/` (daftar kerja), `riset/` (task riset dan hasilnya), `referensi/` (bahan bacaan).
