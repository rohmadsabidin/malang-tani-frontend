import Link from "next/link";
import ProductCard from "@/components/ProductCard";
import { getCategories, getProducts } from "@/lib/api";

export const dynamic = "force-dynamic";

export default async function HomePage() {
  const [categories, products] = await Promise.all([
    getCategories(),
    getProducts(),
  ]);

  const featured = (products ?? []).slice(0, 8);

  return (
    <div>
      



<section className="bg-gradient-to-br from-leaf-700 via-leaf-700 to-leaf-600 text-white">
  <div className="mx-auto max-w-6xl px-4 py-10 md:py-14 lg:py-16">

    <div className="grid grid-cols-1 md:grid-cols-2 gap-8 lg:gap-12 items-center">

      {/* BAGIAN KIRI - KONTEN PROMOSI */}
      <div className="flex flex-col justify-center">

        <p className="mb-3 inline-block w-fit rounded-full bg-white/15 px-3 py-1 text-xs font-semibold uppercase tracking-widest">
          Kebutuhan Pertanian Malang Raya
        </p>

        <h1 className="text-3xl font-bold leading-tight sm:text-4xl lg:text-5xl">
          Tumbuh Bersama,
          <br />
          Panen Melimpah Bersama Malang Tani
        </h1>

        <p className="mt-4 max-w-xl text-sm leading-relaxed text-leaf-100 sm:text-base">
          Sedia pupuk unggul, pupuk subsidi sesuai ketentuan,
          obat-obatan pertanian, benih berkualitas, dan
          perlengkapan untuk kebutuhan kebun dan sawah Anda.
        </p>

        {/* TOMBOL PROMOSI */}
        <div className="mt-6 flex flex-wrap gap-3">

          <Link
            href="/products"
            className="rounded-lg border border-white/60 px-5 py-3 text-sm font-semibold text-white transition hover:bg-white/10"
          >
            Lihat Produk →
          </Link>

        </div>
      </div>

      {/* BAGIAN KANAN - GAMBAR PROMOSI */}
      <div className="relative">

        <div className="relative h-64 overflow-hidden rounded-2xl border border-white/30 shadow-2xl sm:h-80 lg:h-[350px]">

          <img
            src="/images/foto-toko.jpeg"
            alt="Lahan pertanian Malang Raya"
            className="h-full w-full object-cover transition duration-700 hover:scale-105"
          />

          {/* OVERLAY GRADIENT */}
          <div className="absolute inset-0 bg-gradient-to-t from-black/75 via-transparent to-transparent" />

          {/* INFORMASI PROMO */}
          <div className="absolute bottom-0 left-0 right-0 p-5">

            <p className="text-xs font-medium text-green-200">
              Solusi Kebutuhan Pertanian
            </p>

            <h2 className="mt-1 text-xl font-bold text-white sm:text-2xl">
              Malang Tani
            </h2>

            <p className="mt-1 text-sm text-white/90">
              Pupuk, obat pertanian, dan kebutuhan budidaya.
            </p>

          </div>
        </div>

        {/* LABEL PROMO
        <div className="absolute -right-3 -top-3 rounded-full bg-yellow-400 px-4 py-2 text-xs font-bold text-green-900 shadow-lg sm:-right-4">
          Mitra Petani
        </div> */}

      </div>

    </div>
  </div>
</section>


{/* KATEGORI PUPUK & OBAT PERTANIAN */}
<section className="bg-[#F5FAF5] border-y border-green-100">
  <div className="mx-auto max-w-6xl px-4 py-8 md:py-10">

    {/* HEADER KATEGORI */}
    <div className="mb-5 flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">

      <h2 className="text-lg font-bold text-stone-800 md:text-xl">
        Kategori Pupuk & Obat Pertanian
      </h2>

      <p className="text-xs text-stone-500">
        Pilih kategori sesuai kebutuhan fase tanam Anda
      </p>

    </div>

    {/* GRID KATEGORI */}
    <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">

      {/* KATEGORI 1 */}
      <a
        href="/products"
        className="group flex items-center gap-3 rounded-xl border border-stone-200 bg-white p-4 transition-all duration-300 hover:-translate-y-1 hover:border-green-400 hover:shadow-md"
      >
        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-lg bg-green-100 text-green-700 transition group-hover:bg-green-600 group-hover:text-white">
          <svg xmlns="http://www.w3.org/2000/svg" width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
            <path d="M11 20A7 7 0 0 1 4 13c0-5 7-9 7-9s7 4 7 9a7 7 0 0 1-7 7Z"/>
            <path d="M11 20c0-4 2-7 5-9"/>
          </svg>
        </div>

        <div>
          <h3 className="text-sm font-bold text-stone-800 group-hover:text-green-700">
            Pupuk Organik & NPK
          </h3>
          <p className="mt-1 text-xs leading-relaxed text-stone-500">
            Hara lengkap fase vegetatif & buah
          </p>
        </div>
      </a>

      {/* KATEGORI 2 */}
      <a
        href="/products"
        className="group flex items-center gap-3 rounded-xl border border-stone-200 bg-white p-4 transition-all duration-300 hover:-translate-y-1 hover:border-green-400 hover:shadow-md"
      >
        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-lg bg-green-100 text-green-700 transition group-hover:bg-green-600 group-hover:text-white">
          <svg xmlns="http://www.w3.org/2000/svg" width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
            <path d="M12 12v.01"/>
            <path d="M12 2c2 2 3 4 2 6l3-1c1 3-1 5-4 5"/>
            <path d="M10 8C7 7 5 9 5 12c0 2 2 4 4 4"/>
            <path d="M14 13c3 0 5 2 5 5"/>
            <path d="M8 15c-2 2-2 4-1 6"/>
            <path d="M11 17v4"/>
          </svg>
        </div>

        <div>
          <h3 className="text-sm font-bold text-stone-800 group-hover:text-green-700">
            Insektisida & Pestisida
          </h3>
          <p className="mt-1 text-xs leading-relaxed text-stone-500">
            Kendalikan ulat, kutu daun & wereng
          </p>
        </div>
      </a>

      {/* KATEGORI 3 */}
      <a
        href="/products"
        className="group flex items-center gap-3 rounded-xl border border-stone-200 bg-white p-4 transition-all duration-300 hover:-translate-y-1 hover:border-green-400 hover:shadow-md"
      >
        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-lg bg-green-100 text-green-700 transition group-hover:bg-green-600 group-hover:text-white">
          <svg xmlns="http://www.w3.org/2000/svg" width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
            <path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11Z"/>
            <path d="m9 12 2 2 4-4"/>
          </svg>
        </div>

        <div>
          <h3 className="text-sm font-bold text-stone-800 group-hover:text-green-700">
            Fungisida & Bakterisida
          </h3>
          <p className="mt-1 text-xs leading-relaxed text-stone-500">
            Cegah bercak daun & busuk akar
          </p>
        </div>
      </a>

      {/* KATEGORI 4 */}
      <a
        href="/products"
        className="group flex items-center gap-3 rounded-xl border border-stone-200 bg-white p-4 transition-all duration-300 hover:-translate-y-1 hover:border-green-400 hover:shadow-md"
      >
        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-lg bg-green-100 text-green-700 transition group-hover:bg-green-600 group-hover:text-white">
          <svg xmlns="http://www.w3.org/2000/svg" width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
            <path d="M12 2.5S5 10 5 15a7 7 0 0 0 14 0c0-5-7-12.5-7-12.5Z"/>
            <path d="M9 16a3 3 0 0 0 3 3"/>
          </svg>
        </div>

        <div>
          <h3 className="text-sm font-bold text-stone-800 group-hover:text-green-700">
            ZPT & Nutrisi Daun
          </h3>
          <p className="mt-1 text-xs leading-relaxed text-stone-500">
            Dukung pembungaan & bobot panen
          </p>
        </div>
      </a>

    </div>
  </div>
</section>

      

{/* SECTION PRODUK PILIHAN */}

<section className="bg-white py-10 md:py-12">
  <div className="mx-auto max-w-6xl px-4">

    {/* HEADER */}
    <div className="mb-5 flex items-center justify-between">
      <div>
        <h2 className="text-xl font-bold text-stone-900 md:text-2xl">
          Produk Pilihan
        </h2>
        <p className="mt-1 text-sm text-stone-500">
          Pupuk dan obat pertanian pilihan petani Malang Raya bulan ini.
        </p>
      </div>

      <Link
        href="/products"
        className="text-sm font-semibold text-green-700 hover:text-green-900"
      >
        Lihat semua →
      </Link>
    </div>

    {/* FILTER KATEGORI - STATIC */}
    <div className="mb-5 flex flex-wrap gap-2">
      <button className="rounded-full bg-green-700 px-4 py-2 text-xs font-semibold text-white">
        Semua Produk (4)
      </button>

      <button className="rounded-full border border-stone-200 bg-stone-50 px-4 py-2 text-xs font-semibold text-stone-700">
        Pupuk Tanaman (2)
      </button>

      <button className="rounded-full border border-stone-200 bg-stone-50 px-4 py-2 text-xs font-semibold text-stone-700">
        Obat Pertanian (2)
      </button>
    </div>

    {/* GRID PRODUK */}
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-2 lg:grid-cols-4 lg:gap-4">

      {/* PRODUK 1 */}
      <div className="group overflow-hidden rounded-xl border border-stone-200 bg-white transition hover:-translate-y-1 hover:shadow-lg">

        <div className="relative h-36 overflow-hidden bg-stone-100 sm:h-44">
          

          <img
            src="/pupuk/pupuk-npk-16-16-16.webp"
            alt="Pupuk NPK Mutiara"
            className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
          />
        </div>

        <div className="p-3">
          <p className="text-[10px] font-medium text-green-700">
            Pupuk Majemuk · 20 kg
          </p>

          <h3 className="mt-1 text-sm font-bold text-stone-900">
            Pupuk NPK Mutiara 16-16-16
          </h3>

          <p className="mt-2 min-h-10 text-xs leading-relaxed text-stone-500">
            Nutrisi seimbang N-P-K untuk memperkuat akar, batang, dan hasil buah.
          </p>

          <div className="mt-3 border-t border-stone-100 pt-2">
            <p className="text-[10px] text-stone-400 line-through">
              Rp 370.000
            </p>

            <div className="flex items-center justify-between gap-1">
              <span className="text-sm font-bold text-green-700">
                Rp 360.000
              </span>

              <button className="rounded-md bg-green-700 px-2 py-1.5 text-xs font-semibold text-white hover:bg-green-800">
                🛒 Beli
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* PRODUK 2 */}
      <div className="group overflow-hidden rounded-xl border border-stone-200 bg-white transition hover:-translate-y-1 hover:shadow-lg">

        <div className="relative h-36 overflow-hidden bg-stone-100 sm:h-44">
          <span className="absolute left-2 top-2 z-10 rounded-full bg-green-600 px-2 py-1 text-[10px] font-bold text-white">
            Terlaris
          </span>

          <img
            src="/pupuk/gramoxone.jpeg"
            alt="Pupuk Cair BioTani Subur"
            className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
          />
        </div>

        <div className="p-3">
          <p className="text-[10px] font-medium text-green-700">
             Pembasmi Rumput · 1 Liter
          </p>

          <h3 className="mt-1 text-sm font-bold text-stone-900">
             Gramoxone
          </h3>

          <p className="mt-2 min-h-10 text-xs leading-relaxed text-stone-500">
            Obat untuk Membasmi Rumput.
          </p>

          <div className="mt-3 border-t border-stone-100 pt-2">
            <p className="text-[10px] text-stone-400 line-through">
              Rp 78.000
            </p>

            <div className="flex items-center justify-between gap-1">
              <span className="text-sm font-bold text-green-700">
                Rp 68.000
              </span>

              <button className="rounded-md bg-green-700 px-2 py-1.5 text-xs font-semibold text-white hover:bg-green-800">
                🛒 Beli
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* PRODUK 3 */}
      <div className="group overflow-hidden rounded-xl border border-stone-200 bg-white transition hover:-translate-y-1 hover:shadow-lg">

        <div className="relative h-36 overflow-hidden bg-stone-100 sm:h-44">
          {/* <span className="absolute left-2 top-2 z-10 rounded-full bg-rose-700 px-2 py-1 text-[10px] font-bold text-white">
            Promo 10%
          </span> */}

          <img
            src="pupuk/kayabas.jpeg"
            alt="Insektisida Abamektin"
            className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
          />
        </div>

        <div className="p-3">
          <p className="text-[10px] font-medium text-green-700">
            Herbisida Kayabas · 1 Lt
          </p>

          <h3 className="mt-1 text-sm font-bold text-stone-900">
            Kayabas  555 SC
          </h3>

          <p className="mt-2 min-h-10 text-xs leading-relaxed text-stone-500">
            Detail Produk
          </p>

          <div className="mt-3 border-t border-stone-100 pt-2">
            <p className="text-[10px] text-stone-400 line-through">
              Rp 105.000
            </p>

            <div className="flex items-center justify-between gap-1">
              <span className="text-sm font-bold text-green-700">
                Rp 94.000
              </span>

              <button className="rounded-md bg-green-700 px-2 py-1.5 text-xs font-semibold text-white hover:bg-green-800">
                🛒 Beli
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* PRODUK 4 */}
      <div className="group overflow-hidden rounded-xl border border-stone-200 bg-white transition hover:-translate-y-1 hover:shadow-lg">

        <div className="relative h-36 overflow-hidden bg-stone-100 sm:h-44">
          {/* <span className="absolute left-2 top-2 z-10 rounded-full bg-green-600 px-2 py-1 text-[10px] font-bold text-white">
            Siap Kirim
          </span> */}

          <img
            src="/pupuk/gisentro.jpeg"
            alt="Fungisida Mankozeb"
            className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
          />
        </div>

        <div className="p-3">
          <p className="text-[10px] font-medium text-green-700">
            Gisentro · 500 gr
          </p>

          <h3 className="mt-1 text-sm font-bold text-stone-900">
            Gisentro 500 gr
          </h3>

          <p className="mt-2 min-h-10 text-xs leading-relaxed text-stone-500">
            Detail Produk
          </p>

          <div className="mt-3 border-t border-stone-100 pt-2">
            <p className="text-[10px] text-stone-400 line-through">
              Rp 80.000
            </p>

            <div className="flex items-center justify-between gap-1">
              <span className="text-sm font-bold text-green-700">
                Rp 72.000
              </span>

              <button className="rounded-md bg-green-700 px-2 py-1.5 text-xs font-semibold text-white hover:bg-green-800">
                🛒 Beli
              </button>
            </div>
          </div>
        </div>
      </div>

    </div>
  </div>
</section>


{/* SECTION KENAPA MEMILIH MALANG TANI */}

<section className="border-y border-green-100 bg-[#F5FAF5] py-8 md:py-10">
  <div className="mx-auto max-w-6xl px-4">

    {/* JUDUL SECTION */}
    <div className="mb-5">
      <h2 className="text-lg font-bold text-stone-900 md:text-xl">
        Kenapa Petani Memilih Malang Tani
      </h2>
    </div>

    {/* GRID KEUNGGULAN */}
    <div className="grid grid-cols-1 gap-3 md:grid-cols-3 md:gap-4">

      {/* CARD 1 */}
      <div className="group rounded-xl border border-stone-200 bg-white p-4 transition duration-300 hover:-translate-y-1 hover:border-green-300 hover:shadow-md">

        <div className="mb-2 flex h-9 w-9 items-center justify-center rounded-lg bg-green-100 text-green-700 transition group-hover:bg-green-600 group-hover:text-white">

          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="20"
            height="20"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.8"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11Z"/>
            <path d="m9 12 2 2 4-4"/>
          </svg>

        </div>

        <h3 className="text-sm font-bold text-stone-800">
          Produk Resmi & Terdaftar
        </h3>

        <p className="mt-2 text-xs leading-relaxed text-stone-600">
          Seluruh produk pupuk dan obat pertanian memiliki nomor
          pendaftaran resmi Kementan RI dan tanggal kedaluwarsa
          terjamin.
        </p>

      </div>

      {/* CARD 2 */}
      <div className="group rounded-xl border border-stone-200 bg-white p-4 transition duration-300 hover:-translate-y-1 hover:border-green-300 hover:shadow-md">

        <div className="mb-2 flex h-9 w-9 items-center justify-center rounded-lg bg-green-100 text-green-700 transition group-hover:bg-green-600 group-hover:text-white">

          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="20"
            height="20"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.8"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <path d="M3 11a9 9 0 0 1 18 0"/>
            <path d="M5 11v5a2 2 0 0 0 2 2h1v-7H5Z"/>
            <path d="M19 11v5a2 2 0 0 1-2 2h-1v-7h3Z"/>
            <path d="M12 21h3"/>
            <path d="M12 21a2 2 0 0 1-2-2"/>
          </svg>

        </div>

        <h3 className="text-sm font-bold text-stone-800">
          Konsultasi Dosis Gratis
        </h3>

        <p className="mt-2 text-xs leading-relaxed text-stone-600">
          Tim agronom kami siap membantu menentukan dosis dan
          jadwal penggunaan pupuk serta pestisida yang tepat
          untuk tanaman Anda.
        </p>

      </div>

      {/* CARD 3 */}
      <div className="group rounded-xl border border-stone-200 bg-white p-4 transition duration-300 hover:-translate-y-1 hover:border-green-300 hover:shadow-md">

        <div className="mb-2 flex h-9 w-9 items-center justify-center rounded-lg bg-green-100 text-green-700 transition group-hover:bg-green-600 group-hover:text-white">

          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="20"
            height="20"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.8"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <path d="M10 17h4V5H2v12h3"/>
            <path d="M14 9h5l3 4v4h-2"/>
            <circle cx="7.5" cy="17.5" r="2.5"/>
            <circle cx="16.5" cy="17.5" r="2.5"/>
          </svg>

        </div>

        <h3 className="text-sm font-bold text-stone-800">
          Kirim Cepat Malang Raya
        </h3>

        <p className="mt-2 text-xs leading-relaxed text-stone-600">
          Pengiriman di hari yang sama untuk wilayah Kota Malang,
          Kota Batu, Kepanjen, Dau, dan sekitarnya sesuai
          ketersediaan layanan.
        </p>

      </div>

    </div>
  </div>
</section>


      
    </div>
  );
}
