"""Desain Malang Tani: web toko versi responsif (laptop, tablet, HP). Jalankan: python3 mt_responsif.py
Memakai warna, ikon, ilustrasi, dan data produk dari mt_flow.py. Mengimpor mt_flow ikut menulis ulang
4-papan-alur.html (isinya sama). Tiap ukuran memakai CSS container query, jadi satu markup untuk tiga lebar."""
from mt_flow import (SRC, G, G7, G1, G0, AMB, INK, SOFT, LINE, BG, GRAD, CSS, ICONS, icon, pack, brand, field, section, CATS, P)

ICONS["menu"] = "M4 7h16M4 12h16M4 17h16"
ICONS["x"] = "M6 6l12 12M18 6L6 18"

SITE_CSS = """
.vp{container-type:inline-size;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.14);flex:none}
.site{display:flex;flex-direction:column;background:$BG}
.chrome{height:42px;display:flex;align-items:center;gap:7px;padding:0 16px;background:#e7e5e4}
.chrome i{width:11px;height:11px;border-radius:6px;background:#a8a29e;flex:none}
.url{margin-left:14px;background:#fff;border-radius:8px;padding:4px 14px;font-size:13px;color:$SOFT;flex:1;max-width:520px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hd{height:72px;display:flex;align-items:center;gap:30px;padding:0 60px;background:#fff;border-bottom:1px solid $G1}
.nav{display:flex;gap:30px;font-weight:700}
.on{color:$G7}
.sp{flex:1}
.cart{display:flex;align-items:center;gap:8px;font-weight:700}
.ic{position:relative;display:flex}
.bd{position:absolute;right:-9px;top:-9px;width:18px;height:18px;border-radius:9px;background:$AMB;color:#fff;font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center}
.wa{height:40px}
.burger{display:none;width:44px;height:44px;align-items:center;justify-content:center;border-radius:12px;border:1.5px solid $LINE}
.mnu{display:none}
.mi{display:flex;align-items:center;height:48px;padding:0 12px;border-radius:12px;font-weight:700}
.mi.on{background:$G0}
.pad{padding:24px 60px;display:flex;flex-direction:column;gap:18px}
.h1{font-size:28px;font-weight:800}
.h2{display:flex;justify-content:space-between;align-items:center}
.h2 b{font-size:21px}.h2 span{font-size:13px;font-weight:700;color:$G7}
.ft{display:flex;justify-content:space-between;align-items:flex-start;padding:18px 60px;background:#fff;border-top:1px solid $G1;font-size:12px}
.ft .r{text-align:right}
.bar{display:none;position:sticky;bottom:0;gap:10px;padding:10px 16px;background:#fff;border-top:1px solid $LINE;box-shadow:0 -4px 14px rgba(0,0,0,.08)}
.bar .btn{flex:1;height:48px;padding:0 10px}

.hero{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:space-between;min-height:280px;padding:0 50px;border-radius:26px;background:$GRAD;color:#fff}
.hero .wave{position:absolute;right:0;bottom:0;width:640px;height:190px;max-width:100%}
.ht{position:relative;max-width:560px;min-width:0}
.hero h1{font-size:40px;font-weight:800;line-height:1.18}
.hero p{font-size:15px;opacity:.9;margin:14px 0 22px}
.hb{display:flex;gap:12px}
.btn.ghost{border:1.5px solid rgba(255,255,255,.7);color:#fff}
.art{--s:1;position:relative;display:flex;gap:4px;align-items:flex-end;flex:none}
.art svg{width:auto}
.art svg:nth-child(1){height:calc(140px*var(--s))}.art svg:nth-child(2){height:calc(180px*var(--s))}
.art svg:nth-child(3){height:calc(160px*var(--s))}.art svg:nth-child(4){height:calc(140px*var(--s))}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.tile{display:flex;align-items:center;gap:12px;padding:16px;min-width:0}
.ti{display:flex;align-items:center;justify-content:center;width:48px;height:48px;flex:none;border-radius:15px;background:$G1}
.tile b{font-size:16px}.ts{font-size:12px;margin-top:2px}

.pg{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.pcard{display:flex;flex-direction:column;gap:6px;padding:10px;min-width:0}
.th{display:flex;align-items:center;justify-content:center;height:110px;border-radius:14px;background:linear-gradient(135deg,$G0,$G1)}
.th svg{height:88px;width:auto}
.cat{font-size:11px;font-weight:700;color:$G7}
.pn{font-size:14px;line-height:1.3;height:36px;overflow:hidden}
.use{font-size:12px;color:$SOFT}.stk{font-size:11px;color:$SOFT}
.pr{display:flex;justify-content:space-between;align-items:center;margin-top:4px}.pr b{font-size:15px}
.plus{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:10px;background:$G;color:#fff;font-size:20px}

.srow{display:flex;gap:10px;align-items:center}
.srch{display:flex;align-items:center;gap:10px;flex:1;max-width:420px;min-width:0;height:44px;border-radius:12px;padding:0 14px;color:$SOFT;font-size:13px}
.srch span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.chips{display:flex;gap:10px;overflow-x:auto}

.crumb{font-size:13px;color:$SOFT;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dt{display:flex;gap:36px;align-items:flex-start}
.dimg{display:flex;align-items:center;justify-content:center;width:440px;height:400px;flex:none;border-radius:26px;background:linear-gradient(135deg,$G0,$G1)}
.dimg svg{height:310px;width:auto}
.dinfo{display:flex;flex-direction:column;gap:12px;flex:1;min-width:0}
.dtt{font-size:34px;font-weight:800}
.price{font-size:28px;color:$G7}
.acts{display:flex;gap:12px}

.ct{display:flex;gap:28px;align-items:flex-start}
.lines{display:flex;flex-direction:column;gap:12px;flex:1;min-width:0}
.cline{display:grid;grid-template-columns:74px 1fr auto 96px 24px;align-items:center;gap:14px;padding:14px}
.cline .th{width:74px;height:74px}.cline .th svg{height:58px}
.stp{display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:8px;border:1.5px solid $G;color:$G7;font-weight:700}
.cq{display:flex;align-items:center;gap:12px;font-weight:700}
.cs{text-align:right}.cx{color:$SOFT;font-size:16px}
.sum{width:430px;display:flex;flex-direction:column;gap:14px;padding:22px;flex:none}

.okp{display:flex;flex-direction:column;align-items:center;text-align:center;gap:16px;padding:80px 60px}
.okp .ci{display:flex;align-items:center;justify-content:center;width:110px;height:110px;border-radius:55px;background:$G1}
.okb{display:flex;gap:12px;margin-top:8px}

@container (max-width:1023px){
  .hd{padding:0 32px;gap:22px}.nav{gap:22px}.cart .lb{display:none}
  .pad{padding:24px 32px}.ft{padding:18px 32px}
  .hero{min-height:240px;padding:0 32px}.hero h1{font-size:30px}.hero p{margin:10px 0 18px}
  .art{--s:.65}
  .tiles{gap:12px}
  .pg{grid-template-columns:repeat(3,1fr);gap:14px}
  .dt{gap:24px}.dimg{width:300px;height:300px}.dimg svg{height:230px}.dtt{font-size:28px}
  .ct{flex-direction:column;align-items:stretch}.sum{width:auto}
  .okp{padding:70px 32px}
}
@container (max-width:639px){
  .hd{padding:0 16px;gap:12px;height:64px}.nav,.wa{display:none}.burger{display:flex}
  .mnu{display:flex;flex-direction:column;gap:4px;padding:12px 16px 16px;background:#fff;border-bottom:1px solid $G1;box-shadow:0 12px 20px rgba(0,0,0,.08)}
  .mnu .btn{margin-top:8px;height:48px}
  .pad{padding:16px;gap:14px}.h1{font-size:24px}.h2 b{font-size:18px}
  .ft{flex-direction:column;gap:10px;padding:18px 16px}.ft .r{text-align:left}
  .url{margin-left:0}.chrome i{display:none}
  .hero{flex-direction:column;align-items:flex-start;gap:18px;padding:24px 20px 20px;border-radius:20px}
  .hero h1{font-size:27px}.hero p{font-size:14px;margin:10px 0 16px}
  .hb{width:100%}.hb .btn{flex:1;height:48px;padding:0 10px}
  .art{--s:.42;align-self:center}
  .tile{flex-direction:column;text-align:center;padding:12px 6px;gap:8px}.ti{width:40px;height:40px;border-radius:12px}.tile b{font-size:15px}.ts{display:none}
  .pg{grid-template-columns:repeat(2,1fr);gap:10px}
  .th{height:84px}.th svg{height:64px}.pn{font-size:13px}.use{height:30px;overflow:hidden}.plus{width:44px;height:44px}
  .chip{display:flex;align-items:center;height:44px}
  .cart{min-width:44px;height:44px;justify-content:center}.h2 span{display:flex;align-items:center;min-height:44px}
  .cx{display:flex;align-items:center;justify-content:center;height:44px}
  .dt{flex-direction:column;gap:16px;align-items:stretch}.dimg{width:100%;height:240px;border-radius:20px}.dimg svg{height:190px}
  .dtt{font-size:24px}.price{font-size:24px}.acts{display:none}.bar{display:flex}
  .cline{grid-template-columns:64px 1fr auto;grid-template-areas:"ci cn cx" "ci cq cs";gap:8px 12px}
  .cline .th{grid-area:ci;width:64px;height:64px}.cline .th svg{height:50px}
  .cn{grid-area:cn}.cq{grid-area:cq}.cs{grid-area:cs}.cx{grid-area:cx;width:44px;text-align:center}
  .stp{width:44px;height:44px;font-size:18px}
  .sum{padding:18px}.sum .btn{height:48px}
  .okp{padding:50px 20px}.okb{flex-direction:column;width:100%}.okb .btn{height:48px}
}
.fl{font-size:15px;font-weight:700;color:#6b7280}
.rw{display:flex;gap:60px;align-items:flex-start;margin-bottom:90px}
.rt{font-size:22px;font-weight:800;margin-bottom:16px;color:$G7}
.notes{width:380px;padding:22px;flex:none}
.notes b{font-size:16px}.notes ul{margin:10px 0 0 18px;font-size:14px;line-height:1.7;color:$SOFT}
#nav{position:fixed;right:16px;top:16px;z-index:9;display:flex;gap:6px;background:rgba(255,255,255,.92);padding:6px;border-radius:12px;box-shadow:0 4px 16px rgba(0,0,0,.15)}
#nav button{border:0;background:$G1;color:$G7;font-weight:700;font-size:12px;font-family:inherit;border-radius:8px;padding:7px 10px;cursor:pointer}
"""
for k, v in (("$GRAD", GRAD), ("$G7", G7), ("$G1", G1), ("$G0", G0), ("$G", G), ("$AMB", AMB), ("$INK", INK), ("$SOFT", SOFT), ("$LINE", LINE), ("$BG", BG)):
    SITE_CSS = SITE_CSS.replace(k, v)


# ---------- komponen ----------
def site(url, active, content, badge=3, menu=False):
    links = "".join(f'<b class="{"on" if n == active else ""}">{n}</b>' for n in ("Beranda", "Produk", "Tentang"))
    bd = f'<span class="bd">{badge}</span>' if badge else ""
    mnu = ""
    if menu:
        rows = "".join(f'<div class="mi{" on" if n == active else ""}">{n}</div>' for n in ("Beranda", "Produk", "Tentang"))
        mnu = f'<div class="mnu">{rows}<div class="btn primary">{icon("chat", 18)}Tanya via WA</div></div>'
    return (f'<div class="site"><div class="chrome"><i></i><i></i><i></i><div class="url">[alamat web]{url}</div></div>'
            f'<div class="hd">{brand()}<div class="nav">{links}</div><div class="sp"></div>'
            f'<div class="cart"><span class="ic">{icon("cart", 24)}{bd}</span><span class="lb">Keranjang</span></div>'
            f'<div class="btn primary wa">{icon("chat", 17)}Tanya via WA</div><div class="burger">{icon("x" if menu else "menu", 22)}</div></div>{mnu}'
            f'{content.split("<!--after-->")[0]}'
            f'<div class="ft"><div><b style="color:{G7}">Malang Tani</b><div style="margin-top:4px;color:{SOFT}">Toko pertanian untuk petani Malang Raya.</div></div>'
            f'<div class="r" style="color:{SOFT}">[Alamat toko]<br>[Hari dan jam buka]</div></div>{content.partition("<!--after-->")[2]}</div>')


def h2(text, link=""):
    return f'<div class="h2"><b>{text}</b><span>{link}</span></div>'


def pc(key):
    kind, cat, name, use, price, stok = P[key]
    return (f'<div class="card pcard"><div class="th">{pack(kind, 88)}</div><span class="cat">{cat}</span><b class="pn">{name}</b>'
            f'<span class="use">{use}</span><span class="stk">Stok: {stok}</span><div class="pr"><b>{price}</b><span class="plus">+</span></div></div>')


def pg(keys):
    return f'<div class="pg">{"".join(pc(k) for k in keys)}</div>'


def srch(ph):
    return f'<div class="card srch">{icon("search", 18)}<span>{ph}</span></div>'


# ---------- halaman ----------
def home():
    tiles = "".join(f'<div class="card tile"><div class="ti">{icon(i, 26, G7)}</div><div><b>{n}</b><div class="muted ts">{s}</div></div></div>' for n, i, s in CATS)
    hero = ('<div class="hero"><svg class="wave" viewBox="0 0 640 220" preserveAspectRatio="none"><path d="M0 220C130 90 320 80 640 140v80z" fill="#22c55e" opacity=".4"/>'
            '<path d="M140 220C300 120 470 120 640 180v40z" fill="#22c55e" opacity=".55"/></svg>'
            '<div class="ht"><h1>Tanam lebih yakin, panen lebih baik</h1><p>Benih, pupuk, dan pestisida, lengkap dengan penjelasan fungsinya.</p>'
            f'<div class="hb"><div class="btn amber">Lihat produk</div><div class="btn ghost">{icon("chat", 18)}Tanya via WA</div></div></div>'
            f'<div class="art">{pack("benih", 140)}{pack("pupuk", 180)}{pack("obat", 160)}</div></div>')
    return f'<div class="pad">{hero}{h2("Kategori")}<div class="tiles">{tiles}</div>{h2("Produk pilihan", "Lihat semua →")}{pg(["cabai", "tomat", "kandang", "fungi"])}</div>'


def products():
    chips = "".join(f'<span class="chip{" on" if n == "Semua" else ""}">{n}</span>' for n in ["Semua"] + [c[0] for c in CATS])
    return (f'<div class="pad"><b class="h1">Semua Produk</b><div class="srow">{srch("Cari produk… (mis. benih, pupuk)")}<div class="btn primary" style="height:44px">Cari</div></div>'
            f'<div class="chips">{chips}</div><span class="muted" style="font-size:13px">9 produk · digulir ke bawah untuk sisanya</span>'
            f'{pg(["cabai", "tomat", "sawi", "kandang", "npk", "poc", "neem", "tricho"])}</div>')


def detail():
    return (f'<div class="pad"><span class="crumb">Beranda / Pestisida / Trichoderma Biopestisida</span><div class="dt"><div class="dimg">{pack("obat", 310)}</div><div class="dinfo">'
            f'<span style="font-weight:700;font-size:14px;color:{G7}">Pestisida</span><b class="dtt">Trichoderma Biopestisida</b>'
            f'<div class="row" style="gap:18px"><b class="price">Rp25.000</b><b style="font-size:14px;color:#b45309">Stok: 4 tersedia</b></div>'
            f'<div class="acts"><div class="btn outline" style="width:220px">+ Keranjang</div><div class="btn primary">{icon("chat", 19)}Tanya via WhatsApp</div></div>'
            f'{section("leaf", "Fungsinya", "Agens hayati Trichoderma untuk menekan penyakit layu fusarium pada tanah.")}'
            f'{section("sprout", "Cocok untuk (baru)", "[Tanaman dan jenis lahan]")}{section("drop", "Dosis &amp; cara pakai (baru)", "[Salin dari label kemasan]")}'
            f'{section("shield", "Kandungan &amp; izin (baru)", "[Bahan aktif] · No. pendaftaran: [nomor]")}</div></div>'
            f'{h2("Produk serupa")}{pg(["fungi", "neem"])}</div>'
            f'<!--after--><div class="bar"><div class="btn outline">+ Keranjang</div><div class="btn primary">{icon("chat", 18)}Tanya via WA</div></div>')


def cline(key, qty, subtotal):
    kind, _, name, _, price, _ = P[key]
    return (f'<div class="card cline"><div class="th">{pack(kind, 62)}</div><div class="cn"><b style="font-size:15px">{name}</b><div class="muted" style="font-size:13px;margin-top:3px">{price} / item</div></div>'
            f'<div class="cq"><span class="stp">−</span>{qty}<span class="stp">+</span></div><b class="cs">{subtotal}</b><span class="cx">✕</span></div>')


def cart():
    return (f'<div class="pad"><b class="h1">Keranjang Belanja</b><div class="ct"><div class="lines">{cline("cabai", 2, "Rp90.000")}{cline("npk", 1, "Rp28.000")}</div>'
            f'<div class="card sum"><div class="row between"><span class="muted">Total (belum ongkir)</span><b style="font-size:22px">Rp118.000</b></div><div class="muted" style="font-size:12px;margin-top:-6px">Ongkir dihitung admin lewat WhatsApp.</div>'
            f'{field("Nama", "Nama lengkap")}{field("No. WhatsApp", "08xxxxxxxxxx")}{field("Alamat Kirim", "Alamat lengkap pengiriman", 76)}'
            f'<div class="btn primary">{icon("chat", 19)}Pesan via WhatsApp</div></div></div></div>')


def done():
    return (f'<div class="okp"><div class="ci">{icon("check", 58, G7, 2.6)}</div><b style="font-size:30px">Pesanan Berhasil Dikirim!</b>'
            f'<span class="muted" style="font-size:15px">Terima kasih, Budi Santoso. Kami akan menghubungi Anda melalui WhatsApp untuk konfirmasi pesanan.</span>'
            f'<div class="okb"><div class="btn primary">{icon("chat", 19)}Buka WhatsApp</div><div class="btn outline">Lanjut Belanja</div></div></div>')


# ---------- papan ----------
VIEWS = {"laptop": ("Laptop", "≥ 1024 px", 1280), "tablet": ("Tablet", "640–1023 px", 768), "hp": ("HP", "&lt; 640 px", 375)}
ROWS = [
    ("r1", "R1 · Beranda", "/", "Beranda", home, 3, ["laptop", "tablet", "hp"], False, [
        "Laptop: menu teks dan tombol Tanya via WA di header; 3 kategori dan 4 produk sebaris.",
        "Tablet: label Keranjang jadi ikon; kategori 3 sebaris; produk 3 sebaris.",
        "HP: menu masuk ke tombol ☰; banner satu kolom; kategori 3 sebaris tanpa keterangan; produk 2 sebaris."]),
    ("r2", "R2 · Daftar produk", "/products", "Produk", products, 3, ["laptop", "tablet", "hp"], False, [
        "Kolom cari + tombol Cari tetap satu baris di semua ukuran.",
        "Chip kategori tetap satu baris; bila kategori bertambah, baris ini bisa digeser ke samping.",
        "Produk 4 / 3 / 2 kolom. Tombol dan chip minimal 44 px di HP."]),
    ("r3", "R3 · Detail produk", "/products/trichoderma-biopestisida", "Produk", detail, 3, ["laptop", "tablet", "hp"], False, [
        "Laptop dan tablet: gambar di kiri, info di kanan.",
        "HP: gambar penuh lebar di atas, info di bawahnya.",
        "HP: tombol + Keranjang dan Tanya via WA pindah ke bar yang menempel di bawah layar (di gambar ditaruh setelah footer)."]),
    ("r4", "R4 · Keranjang", "/cart", "", cart, 3, ["laptop", "tablet", "hp"], False, [
        "Laptop: daftar barang di kiri, ringkasan dan form di kanan.",
        "Tablet dan HP: ringkasan dan form turun ke bawah daftar.",
        "HP: tiap barang dua baris (nama, lalu jumlah dan subtotal); tombol + dan − 44 px."]),
    ("r5", "R5 · Pesanan tercatat", "/cart", "", done, 0, ["laptop", "tablet", "hp"], False, [
        "Isi di tengah di semua ukuran.",
        "HP: tombol Buka WhatsApp dan Lanjut Belanja ditumpuk, penuh lebar."]),
    ("r6", "R6 · Menu di HP", "/", "Beranda", home, 3, ["hp"], True, [
        "Tombol ☰ membuka daftar Beranda, Produk, Tentang, dan tombol Tanya via WA.",
        "Ikon keranjang dan jumlah barangnya selalu terlihat di header, menu tertutup atau terbuka.",
        "Tombol berubah jadi ✕ saat menu terbuka."]),
]


def row(rid, title_, url, active, builder, badge, views, menu, notes):
    cols = ""
    for v in views:
        name, rng, w = VIEWS[v]
        cols += f'<div class="col" style="gap:10px"><div class="fl">{name} · {rng} · {w} px</div><div class="vp" style="width:{w}px">{site(url, active, builder(), badge, menu)}</div></div>'
    lis = "".join(f"<li>{n}</li>" for n in notes)
    return f'<div id="{rid}"><div class="rt">{title_}</div><div class="rw">{cols}<div class="card notes"><b>Yang berubah</b><ul>{lis}</ul></div></div></div>'


intro = (f'<div style="margin-bottom:50px"><div style="font-size:40px;font-weight:800;color:{G7}">Web toko · tampilan responsif</div>'
         f'<div class="muted" style="font-size:18px;margin-top:4px">Menu Tentang dan semua tombol WhatsApp belum ada di aplikasi. Harga dan stok hanya contoh.</div>'
         f'<div class="card" style="display:flex;gap:40px;padding:22px 26px;margin-top:22px;width:max-content;font-size:15px;line-height:1.6">'
         f'<div><b>Laptop</b><br>1024 px ke atas</div><div><b>Tablet</b><br>640–1023 px</div><div><b>HP</b><br>di bawah 640 px</div>'
         f'<div style="max-width:520px" class="muted">Satu markup untuk ketiganya. Tidak ada geser ke samping. Area sentuh di HP minimal 44 px.</div></div></div>')

W = 3300
SCRIPT = """
const board=document.getElementById('board'),W=board.offsetWidth;let view={x:0,y:0,k:1};
const apply=()=>board.style.transform=`translate(${view.x}px,${view.y}px) scale(${view.k})`;
function fit(){view.k=Math.min(1,innerWidth/W);view.x=(innerWidth-W*view.k)/2;view.y=0;apply();}
function go(id){scrollTo(0,0);const k=Math.min(1,innerWidth/W);view.k=k;view.x=(innerWidth-W*k)/2;view.y=-(document.getElementById(id).offsetTop*k)+20;apply();}
document.fonts.ready.then(()=>{document.body.dataset.size=board.offsetWidth+'x'+board.offsetHeight;if(location.hash)go(location.hash.slice(1));else if(innerWidth<W)fit();});
addEventListener('wheel',e=>{e.preventDefault();
  if(e.ctrlKey||e.metaKey){const k=Math.min(2,Math.max(.1,view.k*Math.exp(-e.deltaY*.01)));
    view.x=e.clientX-(e.clientX-view.x)*k/view.k;view.y=e.clientY-(e.clientY-view.y)*k/view.k;view.k=k;}
  else{view.x-=e.deltaX;view.y-=e.deltaY;}apply();},{passive:false});
let drag;
addEventListener('pointerdown',e=>{if(!e.target.closest('#nav'))drag={x:e.clientX-view.x,y:e.clientY-view.y};});
addEventListener('pointermove',e=>{if(drag&&e.buttons){view.x=e.clientX-drag.x;view.y=e.clientY-drag.y;apply();}});
addEventListener('keydown',e=>{if(e.key==='0')fit();});
"""
nav = '<div id="nav">' + "".join(f'<button onclick="go(\'{r[0]}\')">{r[1].split(" · ")[1]}</button>' for r in ROWS) + "</div>"
html = (f'<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Malang Tani · Web responsif</title><style>{CSS}{SITE_CSS}'
        f'html,body{{width:100%;height:100%;overflow:hidden;background:#e9eae9}}#board{{position:absolute;left:0;top:0;width:{W}px;padding:90px 100px;transform-origin:0 0;background:#e9eae9}}'
        'body{cursor:grab;user-select:none;touch-action:none}</style></head><body>' + nav + '<div id="board">' + intro
        + "".join(row(*r) for r in ROWS) + f'</div><script>{SCRIPT}</script></body></html>')
(SRC.parent / "5-responsif.html").write_text(html)
print("ok")
