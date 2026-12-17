# Referensi: Cloudflare R2 di Mocca

Bahan bacaan untuk developer yang mengerjakan riset R2 Malang Tani (`../riset/2026-12-17-task-riset-r2.md`).
Isinya merangkum cara Mocca (POS kasir) sudah memakai R2. Tidak ada kunci, ID akun, alamat server, atau nilai rahasia di sini.
Fakta di bawah diambil dari kode dan dokumen Mocca per 17 Des 2026. Hal yang berasal dari dokumen dan belum diuji ulang diberi tanda (dok).

## 1. Ringkasan

- Mocca memakai R2 untuk **berkas backup database kasir**, bukan foto produk.
- Alurnya: aplikasi kasir meminta alamat unggah ke backend Go, backend menandatangani **presigned URL** (umur 5 menit), lalu aplikasi mengunggah **langsung ke R2**. Isi berkas tidak pernah lewat backend, dan aplikasi tidak pernah memegang kunci R2.
- **Dev dan production dipisah**: bucket sendiri dan token sendiri. Satu ID akun Cloudflare dipakai bersama.
- Sebelumnya dikerjakan lewat Supabase Edge Function, lalu dipindah ke backend Go. Jebakannya sudah tercatat (bagian 6).

Yang bisa ditiru untuk Malang Tani: pemisahan dev/production, token per bucket, presigned URL, penamaan bucket, cara menyimpan kunci di variabel lingkungan.
Yang **tidak** dicakup Mocca dan perlu riset sendiri: foto yang dibaca publik (domain, cache), CORS dari browser, mengubah ukuran gambar, aturan hapus foto yatim, dev lokal tanpa bucket nyata. Lihat bagian 7.

## 2. Variabel lingkungan

Backend membaca empat variabel (`mocca_be/internal/config/config.go:104-110` dan `:179-182`):

| Variabel | Isi |
|---|---|
| `R2_ACCOUNT_ID` | ID akun Cloudflare saja, bukan alamat lengkap |
| `R2_ACCESS_KEY_ID` | dari token API |
| `R2_SECRET_ACCESS_KEY` | dari token API, hanya tampil sekali |
| `R2_BUCKET` | nama bucket |

Di `docker-compose.server.yml` (`:54-61` untuk production, `:116-130` untuk dev) satu file compose melayani dua layanan:

- production: `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET` (bawaan `mocca-backups-production`)
- dev: `R2_ACCESS_KEY_ID_DEV`, `R2_SECRET_ACCESS_KEY_DEV`, `R2_BUCKET_DEV` (bawaan `mocca-backups-dev`)
- `R2_ACCOUNT_ID` dipakai bersama. Mengubahnya mengubah kedua lingkungan.

Bila salah satu dari keempatnya kosong, server **tetap jalan** dan hanya fitur backup yang mati (`ErrNotConfigured`, `pkg/objectstore/r2.go:26`). Pola ini layak ditiru supaya foto yang belum dikonfigurasi tidak mematikan seluruh API.

## 3. Klien Go (`mocca_be/pkg/objectstore/r2.go`)

Memakai pustaka `minio-go` v7. Inti pengaturannya:

```go
client, err := minio.New(cfg.AccountID+".r2.cloudflarestorage.com", &minio.Options{
    Creds:        credentials.NewStaticV4(cfg.AccessKeyID, cfg.SecretAccessKey, ""),
    Secure:       true,
    Region:       "auto",
    BucketLookup: minio.BucketLookupPath, // WAJIB
})
```

Operasi yang dibungkus: `PresignPut`, `PresignGet`, `StatSize` (404 berarti "belum ada", bukan galat), dan `Delete` (idempoten: objek yang sudah tidak ada bukan galat).
Wiring ada di `cmd/server/main.go:126-134`.

Catatan untuk NestJS: padanan pustakanya belum dipilih. Itu bagian RS6, jangan diasumsikan.

## 4. Menyiapkan di Cloudflare (dok: `mocca/docs/plans/cloudflare-r2/setup_manual_cloudflare_r2_supabase_secrets.md`)

Langkah manual yang dipakai Mocca untuk dev, lalu diulang untuk production:

1. Dasbor Cloudflare, menu **Storage & databases**, lalu **R2**. Aktivasi pertama kali bisa meminta kartu pembayaran walau pemakaian tetap di bawah kuota gratis.
2. **Create bucket** dengan nama per lingkungan: `mocca-backups-dev` dan `mocca-backups-production`. Pola: awalan tetap, akhiran lingkungan, satu bucket per lingkungan supaya data dev tidak tercampur.
3. Location hint dipilih dekat pengguna (Asia-Pasifik bila ada). Storage class **Standard**: dokumen Mocca mencatat kuota gratis hanya untuk kelas ini.
4. **Create Account API Token** (bukan User token). Izin **Object Read & Write**, dibatasi **hanya ke bucket itu** ("Apply to specific buckets only"). Nama token menyebut lingkungan dan fungsinya, mis. `mocca-backup-dev-edge-function`.
5. Halaman konfirmasi menampilkan Access Key ID, Secret Access Key, dan alamat endpoint S3. **Secret hanya tampil sekali.** Bila hilang, token dicabut dan dibuat ulang.
6. Simpan ketiganya di password manager. Jangan di git, jangan di chat.

Angka kuota dan harga di dokumen Mocca bisa sudah berubah. Cek ulang di dokumentasi Cloudflare (RS1).

## 5. Operasi di server

- `mocca_be/scripts/set-r2-env.sh` mengisi dan mengubah variabel R2 di server lewat SSH: menampilkan nilai sekarang dalam bentuk disamarkan, menulis `.env` dengan mode 600 beserta cadangan bertanggal, lalu memeriksa bahwa **token production tidak sama dengan token dev**.
- Menambah baris ke `.env` **tidak berefek** sampai container dibuat ulang: compose di server tidak memakai `env_file`, `.env` hanya untuk interpolasi `${VAR}`.
- Urutan rilis Mocca (dok: `mocca/docs/plans/backup-go-backend/RUNBOOK.md`): isi `.env` **dulu**, baru push kode. Alasannya: pembaruan otomatis membuat ulang container begitu image baru terbit. Bila `.env` belum terisi, fitur mati dengan pesan "belum dikonfigurasi".

## 6. Jebakan yang sudah pernah terjadi

1. **Alamat gaya path wajib.** Mode otomatis `minio-go` menyusun `{bucket}.{akun}.r2.cloudflarestorage.com`, yang tidak dilayani R2 di endpoint akun dan di luar jangkauan sertifikat wildcard. Gejalanya mirip "kunci salah" (dok: catatan memori Mocca).
2. **Jangan menandatangani header apa pun pada presigned PUT, terutama `Content-Type`.** Klien yang mengunggah tanpa header itu akan dibalas `403 SignatureDoesNotMatch`, dan gejalanya juga mirip "kunci salah". Mocca menandatangani hanya `host`.
   - Untuk Malang Tani: unggahan dari **browser** biasanya mengirim `Content-Type`. Apakah itu cocok dengan tanda tangan harus diuji di RS5 dan RS10, jangan diasumsikan.
3. **Hapus baris basis data dulu, baru objeknya.** Gagal ke arah "objek yatim" jauh lebih murah daripada ke arah "data merujuk objek yang sudah tidak ada" (`internal/backup/retention.go`).
4. **Pisahkan token dev dan production, dan buktikan terpisah.** Cek bahwa kedua layanan memang menerima nilai yang berbeda. Kalau blok variabel dev tidak terbaca, pemisahan gagal tanpa gejala (dok: `RUNBOOK.md`, Langkah 1).
5. **Uji jalur yang sudah ada, bukan hanya jalur baru.** Runbook Mocca mewajibkan memulihkan backup lama di perangkat nyata sebelum retensi dinyalakan (dok: `RUNBOOK.md`, Langkah 4). Itu prosedur, bukan hasil uji. Untuk foto: uji juga foto yang diunggah sebelum perubahan.

## 7. Yang belum ada di Mocca (isi riset Malang Tani)

| Hal | Kenapa Mocca tidak punya | Task |
|---|---|---|
| Foto dibaca publik (domain sendiri, cache, atau alamat bertanda tangan) | Backup bersifat privat, hanya presigned URL | RS4 |
| CORS bucket untuk unggahan dari browser | Pengunggahnya aplikasi Flutter, bukan browser | RS5 |
| Mengubah ukuran gambar | Berkas backup bukan gambar | RS7 |
| Hapus foto yatim saat produk dihapus atau foto diganti | Mocca hanya punya retensi backup berdasarkan umur (bawaan 14 hari, `config.go:186`, `BACKUP_RETENTION_DAYS`). Retensi ini bawaannya **mati** dan baru berjalan bila dinyalakan lewat `BACKUP_RETENTION_ENABLED` | RS8 |
| Dev lokal tanpa bucket nyata | Mocca memakai bucket dev nyata | RS9 |
| Pustaka untuk NestJS | Mocca memakai Go | RS6 |

## 8. Sumber di repo Mocca

| Apa | Di mana |
|---|---|
| Klien R2 dan penjelasan presign | `mocca_be/pkg/objectstore/r2.go` |
| Konfigurasi dan wiring | `mocca_be/internal/config/config.go`, `mocca_be/cmd/server/main.go` |
| Variabel prod dan dev | `mocca_be/docker-compose.server.yml` |
| Skrip isi variabel di server | `mocca_be/scripts/set-r2-env.sh` |
| Layanan dan retensi backup | `mocca_be/internal/backup/service.go`, `retention.go` |
| Panduan menyiapkan Cloudflare | `mocca/docs/plans/cloudflare-r2/setup_manual_cloudflare_r2_supabase_secrets.md` |
| Perintah riset awal (pertanyaan: harga, presigned URL, struktur bucket, keamanan; tanpa hasil) | `mocca/docs/plans/research_cloudflare_r2_pengganti_google_drive_pos.md` |
| Runbook rilis dan jebakan | `mocca/docs/plans/backup-go-backend/RUNBOOK.md`, `README.md` |
| Catatan jebakan | `mocca/.claude/memory/project_backup_r2_to_go_backend.md` |

Dokumen riset awal Mocca berisi perintah riset (daftar pertanyaan dan skenario biaya), bukan hasilnya. Jangan menganggapnya sebagai jawaban. Angka biaya tidak ada di sana.
