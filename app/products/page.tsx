
"use client";

import { useMemo, useState } from "react";

const products = [
  {
    id: 1,
    name: "Pupuk NPK Mutiara 16-16-16",
    category: "Pupuk Tanaman",
    description: "Nutrisi seimbang untuk mendukung pertumbuhan akar, batang, dan daun.",
    price: 425000,
    originalPrice: 460000,
    image: "/Pupuk/pupuk-npk-16-16-16.webp",
    badge: "Hemat 8%",
  },
  {
    id: 2,
    name: "Gramoxone",
    category: "Pupuk Tanaman",
    description: "Pupuk organik cair untuk membantu meningkatkan kesuburan tanah.",
    price: 68000,
    originalPrice: 78000,
    image: "/pupuk/gramoxone.jpeg",
    badge: "Terlaris",
  },
  {
    id: 3,
    name: "Gisentro 500 gr",
    category: "Obat Pertanian",
    description: "Produk pengendalian hama tanaman sesuai petunjuk penggunaan.",
    price: 94000,
    originalPrice: 105000,
    image: "/pupuk/gisentro.jpeg",
    badge: "Promo 10%",
  },
  {
    id: 4,
    name: "kayabas 555 SC",
    category: "Obat Pertanian",
    description: "Produk pengendalian penyakit jamur pada tanaman.",
    price: 72000,
    originalPrice: 80000,
    image: "/pupuk/kayabas.jpeg",
    badge: "Siap Kirim",
  },
  {
    id: 5,
    name: "Pupuk Urea 46%",
    category: "Pupuk Tanaman",
    description: "Pupuk nitrogen untuk mendukung pertumbuhan vegetatif tanaman.",
    price: 280000,
    originalPrice: 300000,
    image: "/images/products/pupuk-urea.jpg",
    badge: "Pilihan",
  },
  {
    id: 6,
    name: "Pupuk KCL",
    category: "Pupuk Tanaman",
    description: "Sumber kalium untuk mendukung kualitas dan pertumbuhan tanaman.",
    price: 350000,
    originalPrice: 375000,
    image: "/images/products/pupuk-kcl.jpg",
    badge: "Promo",
  },
  {
    id: 7,
    name: "Herbisida Pertanian",
    category: "Obat Pertanian",
    description: "Produk pengendalian gulma sesuai jenis tanaman dan label produk.",
    price: 85000,
    originalPrice: 95000,
    image: "/images/products/herbisida.jpg",
    badge: "Pilihan",
  },
  {
    id: 8,
    name: "Insektisida Pertanian",
    category: "Obat Pertanian",
    description: "Produk pengendalian serangga pengganggu tanaman.",
    price: 92000,
    originalPrice: 100000,
    image: "/images/products/obat-hama.jpg",
    badge: "Terlaris",
  },
];

const ITEMS_PER_PAGE = 4;

export default function ProductCatalog() {
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("Semua");
  const [currentPage, setCurrentPage] = useState(1);

  const formatPrice = (price: number) =>
    new Intl.NumberFormat("id-ID", {
      style: "currency",
      currency: "IDR",
      maximumFractionDigits: 0,
    }).format(price);

  // FILTER PRODUK
  const filteredProducts = useMemo(() => {
    return products.filter((product) => {
      const matchSearch =
        product.name.toLowerCase().includes(search.toLowerCase());

      const matchCategory =
        category === "Semua" || product.category === category;

      return matchSearch && matchCategory;
    });
  }, [search, category]);

  // PAGINATION
  const totalPages = Math.ceil(
    filteredProducts.length / ITEMS_PER_PAGE
  );

  const startIndex = (currentPage - 1) * ITEMS_PER_PAGE;

  const currentProducts = filteredProducts.slice(
    startIndex,
    startIndex + ITEMS_PER_PAGE
  );

  const changeCategory = (value: string) => {
    setCategory(value);
    setCurrentPage(1);
  };

  const changeSearch = (value: string) => {
    setSearch(value);
    setCurrentPage(1);
  };

  return (
    <section className="min-h-[450px] bg-stone-50 py-10">
      <div className="mx-auto max-w-6xl px-4">

        {/* HEADER */}
        <div className="mb-5">
          <h1 className="text-2xl font-bold text-stone-900">
            Semua Produk
          </h1>
          <p className="mt-1 text-sm text-stone-500">
            Temukan kebutuhan pupuk dan obat pertanian Anda.
          </p>
        </div>

        {/* SEARCH */}
        <div className="mb-5 flex max-w-md gap-2">
          <input
            type="text"
            value={search}
            onChange={(e) => changeSearch(e.target.value)}
            placeholder="Cari produk... (mis. benih, pupuk)"
            className="min-w-0 flex-1 rounded-lg border border-stone-300 bg-white px-3 py-2.5 text-sm outline-none focus:border-green-600 focus:ring-2 focus:ring-green-100"
          />

          <button
            onClick={() => setCurrentPage(1)}
            className="rounded-lg bg-green-600 px-5 py-2.5 text-sm font-semibold text-white hover:bg-green-700"
          >
            Cari
          </button>
        </div>

        {/* FILTER KATEGORI */}
        <div className="mb-6 flex flex-wrap gap-2">

          {[
            { label: "Semua", value: "Semua" },
            { label: "Pupuk Tanaman", value: "Pupuk Tanaman" },
            { label: "Obat Pertanian", value: "Obat Pertanian" },
          ].map((item) => (
            <button
              key={item.value}
              onClick={() => changeCategory(item.value)}
              className={`rounded-full px-4 py-2 text-xs font-semibold transition ${
                category === item.value
                  ? "bg-green-700 text-white"
                  : "border border-stone-200 bg-white text-stone-700 hover:border-green-500"
              }`}
            >
              {item.label}
              {" ("}
              {item.value === "Semua"
                ? products.length
                : products.filter(
                    (p) => p.category === item.value
                  ).length}
              {")"}
            </button>
          ))}

        </div>

        {/* GRID PRODUK */}
        {currentProducts.length > 0 ? (
          <div className="grid grid-cols-2 gap-3 sm:grid-cols-2 lg:grid-cols-4 lg:gap-4">

            {currentProducts.map((product) => (
              <div
                key={product.id}
                className="group overflow-hidden rounded-xl border border-stone-200 bg-white transition duration-300 hover:-translate-y-1 hover:shadow-lg"
              >

                {/* GAMBAR */}
                <div className="relative h-36 overflow-hidden bg-stone-100 sm:h-44">

                  <span className="absolute left-2 top-2 z-10 rounded-full bg-green-700 px-2 py-1 text-[10px] font-bold text-white">
                    {product.badge}
                  </span>

                  <img
                    src={product.image}
                    alt={product.name}
                    className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
                  />

                </div>

                {/* INFORMASI PRODUK */}
                <div className="p-3">

                  <p className="text-[10px] font-medium text-green-700">
                    {product.category}
                  </p>

                  <h2 className="mt-1 min-h-10 text-sm font-bold text-stone-900">
                    {product.name}
                  </h2>

                  <p className="mt-2 min-h-10 text-xs leading-relaxed text-stone-500">
                    {product.description}
                  </p>

                  {/* HARGA */}
                  <div className="mt-3 border-t border-stone-100 pt-2">

                    <p className="text-[10px] text-stone-400 line-through">
                      {formatPrice(product.originalPrice)}
                    </p>

                    <div className="flex items-center justify-between gap-1">

                      <span className="text-sm font-bold text-green-700">
                        {formatPrice(product.price)}
                      </span>

                      <button
                        type="button"
                        className="rounded-md bg-green-700 px-2 py-1.5 text-xs font-semibold text-white hover:bg-green-800"
                      >
                        🛒 Beli
                      </button>

                    </div>
                  </div>

                </div>
              </div>
            ))}

          </div>
        ) : (
          /* EMPTY STATE */
          <div className="flex min-h-40 flex-col items-center justify-center rounded-xl border border-dashed border-stone-300 bg-white p-6 text-center">
            <span className="text-3xl">🔎</span>
            <h3 className="mt-3 font-semibold text-stone-700">
              Produk tidak ditemukan
            </h3>
            <p className="mt-1 text-sm text-stone-500">
              Coba kata kunci atau kategori lain.
            </p>
          </div>
        )}

        {/* PAGINATION */}
        {totalPages > 0 && (
          <div className="mt-8 flex flex-col items-center justify-between gap-4 border-t border-stone-200 pt-5 sm:flex-row">

            <p className="text-xs text-stone-500">
              Menampilkan {startIndex + 1}–
              {Math.min(startIndex + ITEMS_PER_PAGE, filteredProducts.length)}
              {" "}dari {filteredProducts.length} produk
            </p>

            <div className="flex items-center gap-2">

              <button
                onClick={() =>
                  setCurrentPage((prev) => Math.max(prev - 1, 1))
                }
                disabled={currentPage === 1}
                className="rounded-lg border border-stone-200 bg-white px-3 py-2 text-sm text-stone-700 hover:bg-green-50 disabled:cursor-not-allowed disabled:opacity-40"
              >
                ←
              </button>

              {Array.from(
                { length: totalPages },
                (_, index) => index + 1
              ).map((page) => (
                <button
                  key={page}
                  onClick={() => setCurrentPage(page)}
                  className={`h-9 min-w-9 rounded-lg px-3 text-sm font-semibold ${
                    currentPage === page
                      ? "bg-green-700 text-white"
                      : "border border-stone-200 bg-white text-stone-700 hover:bg-green-50"
                  }`}
                >
                  {page}
                </button>
              ))}

              <button
                onClick={() =>
                  setCurrentPage((prev) => Math.min(prev + 1, totalPages))
                }
                disabled={currentPage === totalPages}
                className="rounded-lg border border-stone-200 bg-white px-3 py-2 text-sm text-stone-700 hover:bg-green-50 disabled:cursor-not-allowed disabled:opacity-40"
              >
                →
              </button>

            </div>
          </div>
        )}

      </div>
    </section>
  );
}
