"""Desain Malang Tani: web toko (FE) + CMS, sebagai papan alur. Jalankan: python3 mt_flow.py
Data produk/kategori mengikuti data aplikasi lokal; harga dan stok hanya contoh."""
import json
from pathlib import Path

SRC = Path(__file__).resolve().parent

# Warna sama dengan FE (tailwind.config.ts: leaf-600, leaf-700, leaf-100, leaf-50).
G, G7, G1, G0 = "#16a34a", "#15803d", "#dcfce7", "#f0fdf4"
AMB, INK, SOFT, LINE, BG = "#f59e0b", "#292524", "#6b6560", "#e7e5e4", "#fafaf9"
GRAD = f"linear-gradient(180deg,{G7},{G})"

CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Plus Jakarta Sans',system-ui,sans-serif;color:{INK}}}
.row{{display:flex;align-items:center}} .col{{display:flex;flex-direction:column}}
.between{{justify-content:space-between}} .grow{{flex:1;min-width:0}} .center{{justify-content:center}}
.muted{{color:{SOFT}}} .g{{color:{G7}}}
.card{{background:#fff;border:1px solid {LINE};border-radius:18px}}
.btn{{display:flex;align-items:center;justify-content:center;gap:8px;border-radius:12px;height:46px;font-weight:700;font-size:14px;padding:0 22px;white-space:nowrap}}
.primary{{background:{G};color:#fff}} .outline{{border:1.5px solid {G};color:{G7};background:#fff}} .amber{{background:{AMB};color:#3b2503}}
.chip{{border-radius:99px;padding:8px 16px;font-size:13px;font-weight:600;border:1px solid {LINE};background:#fff;color:{SOFT};white-space:nowrap}}
.chip.on{{background:{G};border-color:{G};color:#fff}}
"""

ICONS = {
    "search": "M11 4a7 7 0 100 14 7 7 0 000-14zM20 20l-4-4",
    "cart": "M4 7h16l-1.5 12h-13zM9 10V6a3 3 0 016 0v4",
    "home": "M4 11l8-7 8 7v9h-5v-6H9v6H4z",
    "grid": "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z",
    "chat": "M21 12a8 8 0 01-8 8H4l2-3a8 8 0 1115-5z",
    "check": "M5 13l4 4L19 7",
    "leaf": "M5 19C5 10 11 5 20 4c0 9-5 15-14 15zM5 20l8-9",
    "shield": "M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6zM9 12l2 2 4-4",
    "sprout": "M12 21v-9M12 12c-5 0-7-3-7-7 5 0 7 3 7 7zM12 14c0-4 3-6 7-6 0 4-3 6-7 6z",
    "sack": "M8 3h8l-1.5 4h-5zM9.5 7C6 10 4.5 13 4.5 16c0 3 2 5 7.5 5s7.5-2 7.5-5c0-3-1.5-6-5-9",
    "tool": "M4 20L15 9M13 4l7 7-3 2-6-6z",
    "drop": "M12 3s7 7 7 11a7 7 0 01-14 0c0-4 7-11 7-11z",
    "pin": "M12 21s7-6 7-11a7 7 0 00-14 0c0 5 7 11 7 11zM12 8a2 2 0 100 4 2 2 0 000-4z",
}


def icon(name, size=22, color="currentColor", sw=1.8):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[name]}"/></svg>')


def pack(kind, h):
    """Ilustrasi pengganti foto produk."""
    body = {
        "benih": f'<rect x="28" y="14" width="64" height="88" rx="6" fill="#fff" stroke="{G7}" stroke-width="2"/><rect x="28" y="14" width="64" height="22" rx="6" fill="{G7}"/>'
                 f'<path d="M60 86V62M60 66c-14 0-18-8-18-18 14 0 18 8 18 18zM60 72c0-10 7-16 18-16 0 10-7 16-18 16z" fill="{G1}" stroke="{G7}" stroke-width="2.5"/>',
        "pupuk": f'<path d="M36 22h48l-6 12c16 12 18 30 18 48 0 14-12 20-36 20s-36-6-36-20c0-18 2-36 18-48z" fill="#fff" stroke="{G7}" stroke-width="2"/>'
                 f'<rect x="34" y="56" width="52" height="28" rx="5" fill="{G7}"/><circle cx="60" cy="70" r="7" fill="{AMB}"/>',
        "obat": f'<rect x="48" y="8" width="24" height="12" rx="3" fill="{G7}"/><rect x="52" y="20" width="16" height="10" fill="#fff" stroke="{G7}" stroke-width="2"/>'
                f'<rect x="34" y="30" width="52" height="72" rx="14" fill="#fff" stroke="{G7}" stroke-width="2"/><rect x="34" y="52" width="52" height="30" fill="{AMB}"/>'
                f'<path d="M60 57s9 9 9 14a9 9 0 01-18 0c0-5 9-14 9-14z" fill="#fff"/>',
        "alat": f'<path d="M30 102L82 30" stroke="#a16207" stroke-width="9" stroke-linecap="round"/><path d="M68 16l36 24-12 24c-14-4-28-14-36-26z" fill="#fff" stroke="{G7}" stroke-width="3" stroke-linejoin="round"/>',
    }[kind]
    return f'<svg height="{h}" viewBox="0 0 120 116">{body}</svg>'


def thumb(kind, h, pack_h, width="100%", radius=14):
    return (f'<div class="row center" style="width:{width};height:{h}px;flex:none;border-radius:{radius}px;'
            f'background:linear-gradient(135deg,{G0},{G1})">{pack(kind, pack_h)}</div>')


def brand(size=20, color=INK):
    return (f'<div class="row" style="gap:10px"><div class="row center" style="width:36px;height:36px;border-radius:12px;background:{G}">{icon("sprout", 22, "#fff", 2)}</div>'
            f'<b style="font-size:{size}px;font-weight:800;color:{color};white-space:nowrap">Malang Tani</b></div>')


def search(ph, h=44):
    return (f'<div class="row card" style="height:{h}px;border-radius:12px;padding:0 14px;gap:10px;color:{SOFT};font-size:13px">'
            f'{icon("search", 18)}<span style="white-space:nowrap">{ph}</span></div>')


def field(label, value, h=44):
    return (f'<div class="col" style="gap:5px"><b style="font-size:13px">{label}</b>'
            f'<div class="card muted" style="height:{h}px;border-radius:10px;padding:12px 14px;font-size:13px">{value}</div></div>')


def section(ic, title_, text):
    return (f'<div class="row card" style="padding:13px;gap:12px;align-items:flex-start"><div class="row center" style="width:34px;height:34px;flex:none;border-radius:11px;background:{G1}">{icon(ic, 19, G7)}</div>'
            f'<div><b style="font-size:14px">{title_}</b><div class="muted" style="font-size:13px;line-height:1.5;margin-top:2px">{text}</div></div></div>')


# ---------- data (mengikuti data aplikasi) ----------
CATS = [("Benih", "sprout", "Benih sayur &amp; tanaman unggul"), ("Pupuk", "sack", "Pupuk organik &amp; anorganik"),
        ("Pestisida", "shield", "Pestisida &amp; obat tanaman aman")]
P = {  # kunci: (gambar, kategori, nama, fungsi singkat, harga, stok)
    "cabai": ("benih", "Benih", "Benih Cabai Merah Keriting", "Cocok untuk dataran tinggi", "Rp45.000", 120),
    "tomat": ("benih", "Benih", "Benih Tomat Apel F1", "Buah padat, tahan penyakit", "Rp52.000", 80),
    "sawi": ("benih", "Benih", "Benih Sawi Hijau", "Siap panen 25–30 hari", "Rp12.000", 199),
    "kandang": ("pupuk", "Pupuk", "Pupuk Kandang Kambing Matang", "Organik, karung 25 kg", "Rp35.000", 60),
    "npk": ("pupuk", "Pupuk", "Pupuk NPK Mutiara 16-16-16", "Mempercepat pertumbuhan", "Rp28.000", 150),
    "poc": ("obat", "Pupuk", "Pupuk Organik Cair Malang Tani", "Memperbaiki struktur tanah", "Rp30.000", 90),
    "fungi": ("obat", "Pestisida", "Fungisida Sistemik", "Mengatasi jamur sayuran", "Rp55.000", 55),
    "neem": ("obat", "Pestisida", "Pestisida Nabati Neem Oil", "Mengendalikan hama penghisap", "Rp38.000", 85),
    "tricho": ("obat", "Pestisida", "Trichoderma Biopestisida", "Menekan layu fusarium", "Rp25.000", 4),
}


def card(key):
    kind, cat, name, use, price, stok = P[key]
    return (f'<div class="card col" style="padding:10px;gap:6px">{thumb(kind, 110, 88)}<span class="g" style="font-size:11px;font-weight:700">{cat}</span>'
            f'<b style="font-size:14px;line-height:1.3;height:36px;overflow:hidden">{name}</b><span class="muted" style="font-size:12px">{use}</span><span class="muted" style="font-size:11px">Stok: {stok}</span>'
            f'<div class="row between" style="margin-top:4px"><b style="font-size:15px">{price}</b><div class="row center primary" style="width:34px;height:34px;border-radius:10px;font-size:20px">+</div></div></div>')


def grid(keys):
    return f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:18px">{"".join(card(k) for k in keys)}</div>'


def title2(text, link=""):
    return f'<div class="row between"><b style="font-size:21px">{text}</b><span class="g" style="font-size:13px;font-weight:700">{link}</span></div>'


# ---------- kerangka halaman web ----------
def web(path, active, content, badge=3):
    links = "".join(f'<b style="color:{G7 if n == active else INK}">{n}</b>' for n in ("Beranda", "Produk", "Tentang"))
    count = f'<span class="row center" style="position:absolute;right:-16px;top:-10px;width:18px;height:18px;border-radius:9px;background:{AMB};color:#fff;font-size:11px;font-weight:800">{badge}</span>' if badge else ""
    chrome = (f'<div class="row" style="height:42px;flex:none;background:#e7e5e4;gap:7px;padding:0 16px">' + '<i style="width:11px;height:11px;border-radius:6px;background:#a8a29e"></i>' * 3 +
              f'<div class="muted" style="margin-left:14px;background:#fff;border-radius:8px;padding:4px 14px;font-size:13px;width:520px">[alamat web]{path}</div></div>')
    header = (f'<div class="row" style="height:72px;flex:none;padding:0 60px;gap:30px;background:#fff;border-bottom:1px solid {G1}">{brand()}<div class="grow"></div>{links}'
              f'<div class="row" style="position:relative;gap:8px;font-weight:700">{icon("cart", 24)}<span>Keranjang</span>{count}</div>'
              f'<div class="btn primary" style="height:40px">{icon("chat", 17)}Tanya via WA</div></div>')
    footer = (f'<div class="row between" style="flex:none;padding:18px 60px;background:#fff;border-top:1px solid {G1};font-size:12px;align-items:flex-start">'
              f'<div><b class="g">Malang Tani</b><div class="muted" style="margin-top:4px">Toko pertanian untuk petani Malang Raya.</div></div>'
              f'<div class="muted" style="text-align:right">[Alamat toko]<br>[Hari dan jam buka]</div></div>')
    return f'{chrome}{header}<div class="col grow" style="overflow:hidden;background:{BG}">{content}</div>{footer}'


def middle(ic, title_, text, button):
    return (f'<div class="col grow center" style="align-items:center;text-align:center;gap:14px">'
            f'<div class="row center" style="width:100px;height:100px;border-radius:50px;background:{G1}">{icon(ic, 48, G7)}</div>'
            f'<b style="font-size:26px">{title_}</b><span class="muted" style="font-size:15px">{text}</span><div class="btn primary" style="margin-top:8px">{button}</div></div>')


def chips(active):
    names = ["Semua"] + [c[0] for c in CATS]
    return '<div class="row" style="gap:10px">' + "".join(f'<span class="chip{" on" if n == active else ""}">{n}</span>' for n in names) + "</div>"


def searchbar(value):
    return f'<div class="row" style="gap:10px"><div style="width:420px">{search(value)}</div><div class="btn primary" style="height:44px">Cari</div></div>'


screens = {}
hero = (f'<div class="row between" style="position:relative;overflow:hidden;height:280px;flex:none;border-radius:26px;background:{GRAD};color:#fff;padding:0 50px">'
        f'<svg style="position:absolute;right:0;bottom:0" width="640" height="190" viewBox="0 0 640 220" preserveAspectRatio="none"><path d="M0 220C130 90 320 80 640 140v80z" fill="#22c55e" opacity=".4"/><path d="M140 220C300 120 470 120 640 180v40z" fill="#22c55e" opacity=".55"/></svg>'
        f'<div style="position:relative;max-width:560px"><div style="font-size:40px;font-weight:800;line-height:1.18">Tanam lebih yakin, panen lebih baik</div>'
        f'<div style="font-size:15px;opacity:.9;margin:14px 0 22px">Benih, pupuk, dan pestisida, lengkap dengan penjelasan fungsinya.</div>'
        f'<div class="row" style="gap:12px"><div class="btn amber">Lihat produk</div><div class="btn" style="border:1.5px solid rgba(255,255,255,.7)">{icon("chat", 18)}Tanya via WA</div></div></div>'
        f'<div class="row" style="position:relative;gap:4px;align-items:flex-end">{pack("benih", 140)}{pack("pupuk", 180)}{pack("obat", 160)}</div></div>')
tiles = "".join(f'<div class="card row grow" style="padding:16px;gap:12px"><div class="row center" style="width:48px;height:48px;flex:none;border-radius:15px;background:{G1}">{icon(i, 26, G7)}</div>'
                f'<div><b style="font-size:16px">{n}</b><div class="muted" style="font-size:12px;margin-top:2px">{s}</div></div></div>' for n, i, s in CATS)
screens["beranda"] = web("/", "Beranda", f'<div class="col" style="padding:24px 60px;gap:18px">{hero}{title2("Kategori")}<div class="row" style="gap:18px">{tiles}</div>'
                         f'{title2("Produk pilihan", "Lihat semua →")}{grid(["cabai", "tomat", "kandang", "fungi"])}</div>')

screens["produk"] = web("/products", "Produk", f'<div class="col" style="padding:28px 60px;gap:16px"><b style="font-size:28px">Semua Produk</b>{searchbar("Cari produk… (mis. benih, pupuk)")}{chips("Semua")}'
                        f'<span class="muted" style="font-size:13px">9 produk · digulir ke bawah untuk sisanya</span>{grid(["cabai", "tomat", "sawi", "kandang", "npk", "poc", "neem", "tricho"])}</div>')


def detail(stock_out=False):
    buttons = (f'<div class="row" style="gap:12px"><div class="btn" style="width:220px;background:#e7e5e4;color:#78716c">Stok habis</div><div class="btn primary">{icon("chat", 19)}Tanya kapan tersedia</div></div>'
               if stock_out else
               f'<div class="row" style="gap:12px"><div class="btn outline" style="width:220px">+ Keranjang</div><div class="btn primary">{icon("chat", 19)}Tanya via WhatsApp</div></div>')
    stock = '<b style="font-size:14px;color:#b91c1c">Stok habis</b>' if stock_out else '<b style="font-size:14px;color:#b45309">Stok: 4 tersedia</b>'
    return web("/products/trichoderma-biopestisida", "Produk",
               f'<div class="col" style="padding:22px 60px;gap:16px"><span class="muted" style="font-size:13px">Beranda / Pestisida / Trichoderma Biopestisida</span>'
               f'<div class="row" style="gap:36px;align-items:flex-start">{thumb("obat", 400, 310, "440px", 26)}<div class="col grow" style="gap:12px">'
               f'<span class="g" style="font-weight:700;font-size:14px">Pestisida</span><b style="font-size:34px;font-weight:800">Trichoderma Biopestisida</b>'
               f'<div class="row" style="gap:18px"><b class="g" style="font-size:28px">Rp25.000</b>{stock}</div>{buttons}'
               f'{section("leaf", "Fungsinya", "Agens hayati Trichoderma untuk menekan penyakit layu fusarium pada tanah.")}'
               f'{section("sprout", "Cocok untuk (baru)", "[Tanaman dan jenis lahan]")}{section("drop", "Dosis &amp; cara pakai (baru)", "[Salin dari label kemasan]")}{section("shield", "Kandungan &amp; izin (baru)", "[Bahan aktif] · No. pendaftaran: [nomor]")}</div></div>'
               f'{title2("Produk serupa")}{grid(["fungi", "neem"])}</div>')


screens["detail"] = detail()


def cart_line(key, qty, subtotal):
    kind, _, name, _, price, _ = P[key]
    step = lambda s: f'<span class="row center outline" style="width:30px;height:30px;border-radius:8px">{s}</span>'
    return (f'<div class="row card" style="padding:14px;gap:14px">{thumb(kind, 74, 62, "74px", 12)}<div class="grow"><b style="font-size:15px">{name}</b><div class="muted" style="font-size:13px;margin-top:3px">{price} / item</div></div>'
            f'<div class="row" style="gap:12px;font-weight:700">{step("−")}{qty}{step("+")}</div><b style="width:96px;text-align:right">{subtotal}</b><span class="muted" style="font-size:16px">✕</span></div>')


def cart_page(error=""):
    return web("/cart", "", '<div class="col" style="padding:28px 60px;gap:18px"><b style="font-size:28px">Keranjang Belanja</b><div class="row" style="gap:28px;align-items:flex-start">'
    f'<div class="col grow" style="gap:12px">{cart_line("cabai", 2, "Rp90.000")}{cart_line("npk", 1, "Rp28.000")}</div>'
    f'<div class="card col" style="width:430px;padding:22px;gap:14px"><div class="row between"><span class="muted">Total (belum ongkir)</span><b style="font-size:22px">Rp118.000</b></div><div class="muted" style="font-size:12px;margin-top:-6px">Ongkir dihitung admin lewat WhatsApp.</div>'
    f'{field("Nama", "Nama lengkap")}{field("No. WhatsApp", "08xxxxxxxxxx")}{field("Alamat Kirim", "Alamat lengkap pengiriman", 76)}{error}<div class="btn primary">{icon("chat", 19)}Pesan via WhatsApp</div></div></div></div>')


screens["keranjang"] = cart_page()
screens["gagal"] = cart_page('<div style="background:#fef2f2;color:#dc2626;border-radius:10px;padding:12px;font-size:13px">Stok "Benih Cabai Merah Keriting" tidak cukup (sisa 1).</div>')
screens["tercatat"] = web("/cart", "", '<div class="col grow center" style="align-items:center;text-align:center;gap:16px">'
    f'<div class="row center" style="width:110px;height:110px;border-radius:55px;background:{G1}">{icon("check", 58, G7, 2.6)}</div><b style="font-size:30px">Pesanan Berhasil Dikirim!</b>'
    '<span class="muted" style="font-size:15px">Terima kasih, Budi Santoso. Kami akan menghubungi Anda melalui WhatsApp untuk konfirmasi pesanan.</span>'
    f'<div class="row" style="gap:12px;margin-top:8px"><div class="btn primary">{icon("chat", 19)}Buka WhatsApp</div><div class="btn outline">Lanjut Belanja</div></div></div>', badge=0)

screens["tentang"] = web("/tentang", "Tentang", '<div class="row" style="padding:40px 60px;gap:40px;align-items:flex-start">'
    f'<div class="row center" style="width:520px;height:440px;border-radius:26px;background:{G1};gap:8px">{pack("benih", 130)}{pack("pupuk", 170)}{pack("obat", 150)}</div>'
    '<div class="col grow" style="gap:14px"><b style="font-size:34px">Tentang Malang Tani</b><div class="muted" style="font-size:15px;line-height:1.6">Toko pertanian untuk petani Malang Raya. [Cerita singkat toko]</div>'
    f'{section("pin", "Alamat", "[Alamat toko]")}{section("check", "Jam buka", "[Hari dan jam]")}{section("chat", "WhatsApp", "[Nomor toko]")}<div class="btn primary" style="width:200px">{icon("chat", 19)}Chat toko</div></div></div>')

screens["kosong"] = web("/products?search=melon", "Produk", f'<div class="col grow" style="padding:28px 60px;gap:16px"><b style="font-size:28px">Semua Produk</b>{searchbar("melon")}{chips("Semua")}'
                        f'{middle("search", "Produk tidak ditemukan", "Coba kata kunci atau kategori lain.", "Tanya via WA")}</div>')
screens["habis"] = detail(True)
screens["404"] = web("/halaman-salah", "", middle("search", "Halaman Tidak Ditemukan", "Halaman atau produk yang Anda cari tidak tersedia.", "Kembali ke Beranda"))
screens["cartkosong"] = web("/cart", "", middle("cart", "Keranjang Masih Kosong", "Yuk mulai belanja kebutuhan pertanian Anda.", "Lihat Produk"), badge=0)

screens["wa"] = ('<div class="row" style="height:42px;flex:none;background:#e7e5e4;padding:0 16px"><div class="muted" style="background:#fff;border-radius:8px;padding:4px 14px;font-size:13px;width:520px">web.whatsapp.com</div></div>'
    f'<div class="row grow" style="align-items:stretch"><div class="col" style="width:330px;background:#fff;border-right:1px solid {LINE};padding:18px;gap:14px;flex:none"><b style="font-size:20px">Chat</b>{search("Cari chat", 40)}'
    f'<div class="row" style="gap:12px;padding:10px;border-radius:12px;background:{G1}"><div class="row center" style="width:42px;height:42px;border-radius:21px;background:{G}">{icon("sprout", 22, "#fff", 2)}</div><b>Malang Tani</b></div></div>'
    f'<div class="col grow"><div class="row" style="height:64px;flex:none;padding:0 24px;background:#f5f5f4;border-bottom:1px solid {LINE}"><b>Malang Tani</b></div>'
    '<div class="col grow" style="background:#f1ede6;padding:30px 60px;gap:14px;font-size:15px;line-height:1.7">'
    '<div style="align-self:flex-end;max-width:620px;background:#d9fdd3;border-radius:14px 4px 14px 14px;padding:14px 18px">Halo Malang Tani, saya Budi Santoso. Saya mau pesan:<br>- 2x Benih Cabai Merah Keriting (Rp90.000)<br>- 1x Pupuk NPK Mutiara 16-16-16 (Rp28.000)<br>Total: Rp118.000<br>Alamat: …</div>'
    '<div style="align-self:flex-start;max-width:520px;background:#fff;border-radius:4px 14px 14px 14px;padding:14px 18px">Baik Pak Budi, stok ada. Ongkir ke alamat Bapak kami hitung dulu ya.</div></div>' '</div></div>')


# ---------- admin ----------
def admin(active, title_, content, action=""):
    menu = "".join(
        f'<div class="row" style="gap:10px;padding:10px 12px;border-radius:12px;font-size:13px;font-weight:700;{"background:rgba(255,255,255,.18)" if m == active else "opacity:.8"}">{icon(i, 18)}{m}</div>'
        for i, m in [("home", "Dashboard"), ("cart", "Pesanan"), ("grid", "Produk"), ("leaf", "Kategori"), ("pin", "Pengaturan")])
    return (f'<div class="row" style="height:100%;align-items:stretch;background:{BG}"><div class="col" style="width:200px;background:{GRAD};color:#fff;padding:18px 12px;gap:4px;flex:none">'
            f'<div style="margin:0 0 18px 4px">{brand(15, "#fff")}</div>{menu}<div class="grow"></div><div style="padding:10px 12px;font-size:13px;font-weight:700;opacity:.85">Keluar</div></div>'
            f'<div class="col grow" style="padding:24px 28px;gap:16px"><div class="row between"><b style="font-size:22px">{title_}</b>{action}</div>{content}</div></div>')


def badge(s):
    bg, fg = {"MENUNGGU": ("#fef3c7", "#b45309"), "DIPROSES": ("#dbeafe", "#1d4ed8"), "SELESAI": (G1, G7), "BATAL": ("#fee2e2", "#b91c1c")}[s]
    return f'<span style="background:{bg};color:{fg};border-radius:99px;padding:3px 10px;font-size:11px;font-weight:700">{s}</span>'


def table(head, rows):
    cols = "grid-template-columns:2fr " + "1fr " * (len(head) - 1)
    line = lambda cells, style: f'<div style="display:grid;{cols};align-items:center;padding:12px 16px;gap:8px;{style}">{"".join(f"<div>{c}</div>" for c in cells)}</div>'
    return ('<div class="card" style="font-size:13px">' + line(head, f"font-size:11px;font-weight:800;color:{SOFT}")
            + "".join(line(r, f"border-top:1px solid {LINE}") for r in rows) + "</div>")


def small(text, cls="primary"):
    return f'<div class="btn {cls}" style="height:36px;font-size:12px;border-radius:10px;padding:0 16px">{text}</div>'


def stat(label, value):
    return f'<div class="card col grow" style="padding:14px 16px;gap:4px"><span class="muted" style="font-size:11px;font-weight:700">{label}</span><b style="font-size:21px">{value}</b></div>'


def inp(label, value, h=36):
    return (f'<div class="col grow" style="gap:4px"><b style="font-size:11px">{label}</b>'
            f'<div class="card muted" style="height:{h}px;border-radius:10px;padding:9px 12px;font-size:12px">{value}</div></div>')


edit = '<b class="g">Edit</b> &nbsp; <b style="color:#b91c1c">Hapus</b>'
hapus = '<b style="color:#b91c1c">Hapus</b>'
pilih = lambda v: f'<span class="card" style="border-radius:8px;padding:4px 10px;font-size:11px">{v} ▾</span>'
see = '<b class="g">Lihat</b>'
ORDERS = [["Budi Santoso", "16 Des", "Rp118.000", badge("MENUNGGU"), see], ["Siti Aminah", "15 Des", "Rp52.000", badge("DIPROSES"), see],
          ["Agus Wijaya", "14 Des", "Rp90.000", badge("SELESAI"), see], ["Dewi Lestari", "12 Des", "Rp30.000", badge("BATAL"), see]]
HEAD = ["PEMESAN", "TANGGAL", "TOTAL", "STATUS", ""]

screens["login"] = (f'<div class="row center" style="height:100%;background:{GRAD}"><div class="card col" style="width:360px;padding:28px;gap:14px">'
    f'{brand(20)}<span class="muted" style="font-size:13px">Masuk untuk mengelola toko</span>{field("Username", "Username")}{field("Password", "••••••••")}<div class="btn primary">Masuk</div></div></div>')
screens["dashboard"] = admin("Dashboard", "Dashboard",
    f'<div class="row" style="gap:12px">{stat("PESANAN BARU", "1")}{stat("PENDAPATAN", "Rp90.000")}{stat("PRODUK", "9")}{stat("STOK MENIPIS", "1")}</div>'
    f'<b style="font-size:14px">Pesanan terbaru</b>{table(HEAD, ORDERS[:3])}')
screens["pesanan"] = admin("Pesanan", "Pesanan", table(["PEMESAN", "TANGGAL", "TOTAL", "STATUS", "UBAH STATUS", ""],
    [r[:4] + [pilih(st), r[4]] for r, st in zip(ORDERS, ["MENUNGGU", "DIPROSES", "SELESAI", "BATAL"])]))
screens["pesanandetail"] = admin("Pesanan", "Pesanan Budi Santoso",
    f'<div>{badge("MENUNGGU")}</div>'
    + table(["BARANG", "JUMLAH", "SUBTOTAL"], [["Benih Cabai Merah Keriting", "2", "Rp90.000"], ["Pupuk NPK Mutiara 16-16-16", "1", "Rp28.000"], ["<b>Total</b>", "", "<b>Rp118.000</b>"]])
    + '<div class="card" style="padding:14px 16px;font-size:13px;line-height:1.7">No. WhatsApp: 08xxxxxxxxxx<br>Alamat: [Alamat pembeli]</div>'
    f'<div class="row" style="gap:10px">{small("Konfirmasi (Diproses)")}{small("Tandai selesai", "outline")}{small("Batalkan", "outline")}{small("Chat pembeli (baru)", "outline")}</div>'
    '<span class="muted" style="font-size:12px">Stok berkurang saat pesanan dibuat. Pesanan yang dibatalkan mengembalikan stok (baru).</span>')
screens["daftarproduk"] = admin("Produk", "Produk", f'<div class="row" style="gap:10px"><div class="grow">{search("Cari nama produk", 40)}</div>{pilih("Semua kategori")}</div>' + table(["PRODUK", "KATEGORI", "HARGA", "STOK", "AKSI"], [
    ["Benih Cabai Merah Keriting", "Benih", "Rp45.000", "120", edit], ["Pupuk NPK Mutiara 16-16-16", "Pupuk", "Rp28.000", "150", edit],
    ["Fungisida Sistemik", "Pestisida", "Rp55.000", "55", edit], ["Trichoderma Biopestisida", "Pestisida", "Rp25.000", '<b style="color:#b45309">4</b>', edit]]), small("+ Tambah produk"))
screens["form"] = admin("Produk", "Tambah Produk",
    f'<div class="row" style="gap:12px">{inp("Nama *", "Nama produk")}{inp("Kategori *", "Pilih kategori")}</div>'
    f'<div class="row" style="gap:12px">{inp("Harga (Rp) *", "0")}{inp("Stok *", "0")}{inp("Foto (baru)", "Pilih foto")}</div>'
    f'<div class="row" style="gap:12px">{inp("Slug", "otomatis dari nama")}{inp("Emoji", "🌱")}</div>'
    f'<div class="row">{inp("Deskripsi / fungsi", "Apa kegunaan produk ini", 56)}</div>'
    f'<div class="row" style="gap:12px">{inp("Cocok untuk (baru)", "Tanaman, jenis lahan", 56)}{inp("Dosis &amp; cara pakai (baru)", "Salin dari label", 56)}</div>'
    f'<div class="row" style="gap:12px">{inp("Kandungan (baru)", "Bahan aktif")}{inp("No. pendaftaran (baru)", "Dari label kemasan")}</div>'
    f'<div class="row" style="gap:10px;justify-content:flex-end">{small("Batal", "outline")}{small("Simpan produk")}</div>')
screens["kategori"] = admin("Kategori", "Kategori", table(["NAMA", "KETERANGAN", "AKSI"], [[n, s, hapus] for n, _, s in CATS]), small("+ Tambah kategori"))
screens["pengaturan"] = admin("Pengaturan", "Pengaturan Toko",
    f'<div class="card col" style="padding:18px;gap:12px;max-width:520px">{inp("Nomor WhatsApp toko", "08xxxxxxxxxx")}{inp("Alamat", "Alamat toko", 56)}{inp("Jam buka", "Hari dan jam")}<div>{small("Simpan")}</div></div>'
    '<span class="muted" style="font-size:12px">Dipakai tombol WA, halaman Tentang, dan bagian bawah web.</span>')

# ---------- papan ----------
X = lambda c: 100 + c * 1140
W, H = 4620, 5010
WEBS = [("beranda", "Beranda", 0, 300), ("produk", "Daftar produk", 1, 300), ("detail", "Detail produk", 2, 300), ("keranjang", "Keranjang", 3, 300),
        ("tentang", "Tentang toko (baru)", 0, 1300), ("kosong", "Pencarian kosong", 1, 1300), ("habis", "Stok habis", 2, 1300), ("tercatat", "Pesanan tercatat", 3, 1300),
        ("404", "Halaman tidak ditemukan", 0, 2300), ("cartkosong", "Keranjang kosong", 1, 2300), ("gagal", "Keranjang: pesanan gagal", 2, 2300), ("wa", "WhatsApp Web (baru, di luar web toko)", 3, 2300)]
DESKS = [("login", "Login", 0, 3450), ("dashboard", "Dashboard", 1, 3450), ("pesanan", "Daftar pesanan", 2, 3450), ("pesanandetail", "Detail pesanan (baru)", 3, 3450),
         ("daftarproduk", "Daftar produk", 0, 4270), ("form", "Form produk", 1, 4270), ("kategori", "Kategori", 2, 4270), ("pengaturan", "Pengaturan toko (baru)", 3, 4270)]

# [dari layar, teks tombol, ke layar, label]
LINKS = [
    ["beranda", "Lihat semua →", "produk", "lihat semua"], ["beranda", "Tentang", "tentang", ""],
    ["produk", "Trichoderma Biopestisida", "detail", "pilih produk"], ["produk", "Cari", "kosong", "tidak ada hasil"],
    ["detail", "+ Keranjang", "keranjang", "buka keranjang"], ["detail", "Stok: 4 tersedia", "habis", "jika stok 0"],
    ["keranjang", "Pesan via WhatsApp", "tercatat", "tersimpan"], ["tercatat", "Buka WhatsApp", "wa", ""],
    ["login", "Masuk", "dashboard", ""], ["dashboard", "Pesanan terbaru", "pesanan", ""], ["pesanan", "Lihat", "pesanandetail", ""], ["daftarproduk", "+ Tambah produk", "form", ""],
]


def frame(key, label, x, y, h, inner):
    return (f'<div style="position:absolute;left:{x}px;top:{y - 28}px;font-size:16px;font-weight:700;color:#6b7280">{label}</div>'
            f'<div id="{key}" style="position:absolute;left:{x}px;top:{y}px;width:1000px;height:{h}px;overflow:hidden;background:#fff;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.14)">{inner}</div>')


frames = "".join(frame(k, f"W{i + 1} · {n}", X(c), y, 880, f'<div class="col" style="zoom:.78125;width:1280px;height:1126px">{screens[k]}</div>')
                 for i, (k, n, c, y) in enumerate(WEBS))
frames += "".join(frame(k, f"A{i + 1} · {n}", X(c), y, 660, screens[k]) for i, (k, n, c, y) in enumerate(DESKS))


def title(y, text, sub):
    return f'<div style="position:absolute;left:100px;top:{y}px"><div style="font-size:40px;font-weight:800;color:{G7}">{text}</div><div class="muted" style="font-size:18px">{sub}</div></div>'


SCRIPT = """
const W=%d,H=%d,LINKS=%s,board=document.getElementById('board'),svg=document.getElementById('wires');
const box=el=>{const r=el.getBoundingClientRect(),b=board.getBoundingClientRect(),k=b.width/W;
  return {l:(r.left-b.left)/k,t:(r.top-b.top)/k,w:r.width/k,h:r.height/k};};
let view={x:0,y:0,k:1};
const apply=()=>board.style.transform=`translate(${view.x}px,${view.y}px) scale(${view.k})`;
function focusOn(id){const t=box(document.getElementById(id));view.k=Math.min(1,(innerHeight-60)/t.h,(innerWidth-40)/t.w);
  view.x=innerWidth/2-(t.l+t.w/2)*view.k;view.y=innerHeight/2-(t.t+t.h/2)*view.k;apply();}
function fit(){view.k=Math.min(innerWidth/W,innerHeight/H,1);view.x=(innerWidth-W*view.k)/2;view.y=0;apply();}
function wire(d,color,dash){svg.insertAdjacentHTML('beforeend',`<path d="${d}" fill="none" stroke="${color}" stroke-width="3" ${dash?'stroke-dasharray="10 8"':''} marker-end="url(#${color=='#0d99ff'?'a':'b'})"/>`);}
const tags=[];function tag(x,y,text,color){tags.push([x,y,text,color]);}
function drawTag(x,y,text,color){const w=text.length*8.2+22;svg.insertAdjacentHTML('beforeend',`<rect x="${x-w/2}" y="${y-14}" width="${w}" height="28" rx="14" fill="${color}"/><text x="${x}" y="${y+5}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">${text}</text>`);}
document.fonts.ready.then(()=>{
  const missing=[];
  for(const [from,text,to,label] of LINKS){
    const fr=document.getElementById(from);
    const el=[...fr.querySelectorAll('*')].filter(e=>e.textContent.trim()===text)[0];
    if(!el){missing.push(from+': '+text);continue;}
    el.style.outline='3px solid #0d99ff';el.style.outlineOffset='2px';el.style.cursor='pointer';
    el.addEventListener('click',()=>focusOn(to));
    const s=box(el),f=box(fr),t=box(document.getElementById(to)),below=t.t>f.t+f.h;
    let x1,y1,x2,y2,d,mx,my;
    if(below){
      // ke layar di bawahnya: lewat sela di kanan layar asal supaya tidak menutupi isi
      const gx=f.l+f.w+44,yy=f.t+f.h+40;x2=t.l+t.w/2;y2=t.t-34;
      if(from==='tercatat'){x1=s.l+s.w/2;y1=s.t+s.h;d=`M${x1} ${y1} C${x1} ${y1+220} ${x2} ${y2-220} ${x2} ${y2}`;}
      else if(s.t-f.t<140){x1=s.l+s.w/2;d=`M${x1} ${s.t} V${f.t-10} H${gx} V${yy} H${x2} V${y2}`;}
      else{d=`M${s.l+s.w} ${s.t+s.h/2} H${gx} V${yy} H${x2} V${y2}`;}
      mx=x2;my=from==='tercatat'?y2-40:yy;
    }else{
      x1=s.l+s.w;y1=s.t+s.h/2;x2=t.l-6;y2=Math.min(Math.max(y1,t.t+60),t.t+t.h-60);const c=Math.max(70,(x2-x1)/2);
      d=`M${x1} ${y1} C${x1+c} ${y1} ${x2-c} ${y2} ${x2} ${y2}`;mx=(f.l+f.w+t.l)/2;my=(y1+y2)/2;
      if(from==='detail'){y2=s.t+s.h+5;d=`M${s.l+s.w/2} ${s.t+s.h} V${y2} H${x2}`;my=y2;}
    }
    wire(d,'#0d99ff');if(label)tag(mx,my,label,'#0d99ff');
  }
  const a=box(document.getElementById('tercatat')),z=box(document.getElementById('pesanan')),gx=a.l+a.w+74,x=z.l+z.w/2,yy=z.t-150;
  wire(`M${a.l+a.w} ${a.t+160} H${gx} V${yy} H${x} V${z.t-34}`,'#f59e0b',true);tag(x+420,yy,'pesanan masuk ke CMS','#b45309');
  tags.forEach(t=>drawTag(...t));
  document.body.dataset.missing=missing.join(' | ');
  if(innerWidth<W)fit();
});
addEventListener('wheel',e=>{e.preventDefault();
  if(e.ctrlKey||e.metaKey){const k=Math.min(2,Math.max(.1,view.k*Math.exp(-e.deltaY*.01)));
    view.x=e.clientX-(e.clientX-view.x)*k/view.k;view.y=e.clientY-(e.clientY-view.y)*k/view.k;view.k=k;}
  else{view.x-=e.deltaX;view.y-=e.deltaY;}apply();},{passive:false});
let drag;
addEventListener('pointerdown',e=>drag={x:e.clientX-view.x,y:e.clientY-view.y});
addEventListener('pointermove',e=>{if(drag&&e.buttons){view.x=e.clientX-drag.x;view.y=e.clientY-drag.y;apply();}});
addEventListener('keydown',e=>{if(e.key==='0')fit();});
""" % (W, H, json.dumps(LINKS, ensure_ascii=False))

markers = "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
                  for i, c in (("a", "#0d99ff"), ("b", "#f59e0b")))
html = (f'<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Malang Tani · Papan alur</title><style>{CSS}'
        f'html,body{{width:100%;height:100%;overflow:hidden;background:#e9eae9}}#board{{position:absolute;width:{W}px;height:{H}px;transform-origin:0 0;background:#e9eae9}}'
        'body{cursor:grab;user-select:none;touch-action:none}</style></head><body><div id="board">'
        + title(90, "Web toko (FE)", "Belum ada di aplikasi: semua tombol WhatsApp, menu Tentang, dan yang bertanda (baru). Harga dan stok hanya contoh.")
        + title(3300, "Admin (CMS)", "Menu samping membuka Pesanan, Produk, Kategori, dan Pengaturan.")
        + frames
        + f'<svg id="wires" width="{W}" height="{H}" style="position:absolute;left:0;top:0;pointer-events:none"><defs>{markers}</defs></svg></div>'
        f'<script>{SCRIPT}</script></body></html>')
(SRC.parent / "4-papan-alur.html").write_text(html)
print("ok", W, H)
