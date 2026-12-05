# -*- coding: utf-8 -*-
"""Generator website MASTER SETRIKA.  Jalankan: python3 build.py  ->  index.html"""
import json
from html import escape as E
from urllib.parse import quote
import data as D

B, C = D.BUSINESS, D.CONTACT
MAPS_VIEW = "https://www.google.com/maps/search/?api=1&query=" + quote(D.MAPS_QUERY)
MAPS_DIR = "https://www.google.com/maps/dir/?api=1&destination=" + quote(D.MAPS_QUERY)
MAPS_EMBED = "https://www.google.com/maps?q=" + quote(D.MAPS_QUERY) + "&output=embed"


def wa(msg="Halo Master Setrika, saya ingin bertanya tentang layanan laundry."):
    return "https://wa.me/%s?text=%s" % (C["wa"], quote(msg)) if C["wa"] else ""


TEL = ("tel:" + C["phone"]) if C["phone"] else ""
IG = ("https://www.instagram.com/%s/" % C["ig"].strip("@/")) if C["ig"] else ""

P = {
    "iron": '<path d="M3 17h17a1 1 0 0 0 1-1c0-4-3-8-8-8H8a5 5 0 0 0-5 5z"/><path d="M8 12h6M3 20h18"/>',
    "wash": '<rect x="4" y="3" width="16" height="18" rx="2.5"/><circle cx="12" cy="13.5" r="4.5"/><path d="M7.5 6.5h.01M10.5 6.5h.01"/>',
    "fold": '<path d="M4 8l8-4 8 4-8 4z"/><path d="M4 12l8 4 8-4M4 16l8 4 8-4"/>',
    "shoe": '<path d="M3 15v-3l5 1 3-4 3 3c3 .5 6 1.5 7 3v2a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/><path d="M3 17h18"/>',
    "stroller": '<path d="M5 6h3l2 8h8a4 4 0 0 0-4-8h-4"/><circle cx="9" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>',
    "sofa": '<path d="M5 11V8a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v3"/><path d="M3 12a2 2 0 0 1 4 0v2h10v-2a2 2 0 0 1 4 0v5H3z"/><path d="M6 17v2M18 17v2"/>',
    "rug": '<rect x="3" y="6" width="18" height="12" rx="1.5"/><path d="M7 10h10v4H7zM3 9h2M3 15h2M19 9h2M19 15h2"/>',
    "curtain": '<path d="M3 4h18"/><path d="M5 4c0 6 0 12-1 16h6c-1-4-1-10-1-16M19 4c0 6 0 12 1 16h-6c1-4 1-10 1-16"/>',
    "bed": '<path d="M3 18V7M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="1.8"/>',
    "blanket": '<path d="M4 7c3-2 5 2 8 0s5 2 8 0v10c-3 2-5-2-8 0s-5-2-8 0z"/><path d="M4 12c3-2 5 2 8 0s5 2 8 0"/>',
    "pillow": '<path d="M5 8c4-2 10-2 14 0 1.5 3 1.5 5 0 8-4 2-10 2-14 0-1.5-3-1.5-5 0-8z"/>',
    "bag": '<path d="M5 9h14l1 11H4z"/><path d="M9 9V7a3 3 0 0 1 6 0v2"/>',
    "helmet": '<path d="M3 15a9 9 0 0 1 18 0v2a1 1 0 0 1-1 1H8l-1-3H3z"/><path d="M13 11h8"/>',
    "bear": '<circle cx="12" cy="13" r="6.5"/><circle cx="6.8" cy="6.8" r="2.3"/><circle cx="17.2" cy="6.8" r="2.3"/><path d="M10 13h.01M14 13h.01M11 16h2"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "route": '<circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="6" r="2.2"/><path d="M8.2 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.8"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "wa": '<path d="M4 20l1.3-4.2A8 8 0 1 1 8.4 18.8z"/><path d="M9 9.5c.3 2.4 2.1 4.2 4.5 4.8l1.3-1.2-1.8-1-.8.7c-.8-.3-1.6-1.1-1.9-1.9l.7-.8-1-1.8z"/>',
    "phone": '<path d="M6 4h3l1.5 4-2 1.3a11 11 0 0 0 5.2 5.2L15 12.5l4 1.5v3a2 2 0 0 1-2 2A13 13 0 0 1 4 6a2 2 0 0 1 2-2z"/>',
    "ig": '<rect x="4" y="4" width="16" height="16" rx="4.5"/><circle cx="12" cy="12" r="3.6"/><circle cx="16.8" cy="7.2" r=".8"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "bolt": '<path d="M13 3L5 13h6l-1 8 8-10h-6z"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}


def sprite():
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true">%s</svg>' % "".join(
        '<symbol id="i-%s" viewBox="0 0 24 24">%s</symbol>' % (k, v) for k, v in P.items())


def ic(n, cls="ic"):
    return '<svg class="%s" aria-hidden="true"><use href="#i-%s"/></svg>' % (cls, n)


def dims(f):
    try:
        from PIL import Image
        w, h = Image.open("assets/img/" + f).size
        return ' width="%d" height="%d"' % (w, h)
    except Exception:
        return ""


def rp(price, unit):
    if price is None:
        return '<b class="ask">Tanya harga</b>'
    return '<b>Rp %s%s</b>' % (price, '<small>%s</small>' % unit if unit else "")


def chips_html():
    return "".join('<button class="chip%s" data-filter="%s" type="button">%s</button>' % (
        " is-active" if k == "all" else "", k, E(l)) for k, l in D.GROUPS)


def services_html():
    out = []
    for s in D.SERVICES:
        rows = "".join('<li><span>%s</span><i aria-hidden="true"></i>%s</li>' % (E(l), rp(p, u)) for l, p, u in s["rows"])
        note = '<p class="svc__note">%s</p>' % E(s["note"]) if s.get("note") else ""
        keys = " ".join([s["name"]] + [r[0] for r in s["rows"]]).lower()
        link = wa("Halo Master Setrika, saya ingin tanya layanan %s." % s["name"])
        out.append(
            '<article class="svc" data-cat="%s" data-s="%s"><figure class="svc__ph"><img src="assets/img/%s" alt="Foto %s" loading="lazy"%s></figure><header>%s<h3>%s</h3></header><ul class="svc__rows">%s</ul>%s'
            '<a class="svc__ask" href="%s" target="_blank" rel="noopener">%sTanya via WhatsApp</a></article>' % (
                s["group"], E(keys), s["img"], E(s["name"]), dims(s["img"]), ic(s["icon"], "ic ic--lg"), E(s["name"]), rows, note, link, ic("wa")))
    return "".join(out)


def express_html():
    return "".join('<li><span class="ex__t">%s</span><span class="ex__n">%s</span><b>Rp %s<small>/kg</small></b></li>' % (
        E(t), E(n), p) for t, n, p in D.EXPRESS)


def hours_html():
    return "".join('<li data-day="%s"><span>%s</span><span>%s</span></li>' % (
        k, n, ("%s – %s" % tuple(D.HOURS[k][i].replace(":", ".") for i in (0, 1))) if k in D.HOURS else "—") for k, n in D.DAYS)


ld = {
    "@context": "https://schema.org", "@type": "DryCleaningOrLaundry", "name": "Master Setrika Express Laundry",
    "image": "assets/img/gerai.jpg", "telephone": C["phone"], "hasMap": MAPS_VIEW, "sameAs": [IG],
    "address": {"@type": "PostalAddress", "streetAddress": B["street"], "addressLocality": B["locality"],
                "addressRegion": B["region"], "postalCode": B["postal"], "addressCountry": "ID"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": [
        "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "07:30", "closes": "18:00"}],
}

TITLE = "Master Setrika Express Laundry — Cuci, Setrika & Laundry Satuan di Kota Cirebon"
DESC = "Master Setrika Express Laundry di Jl. Pelandakan, Kota Cirebon. Cuci setrika, cuci lipat, expres 3 jam, sepatu, sofa, karpet, helm, dan lainnya. Lihat daftar harga & pesan via WhatsApp."

HTML = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="./">
<meta property="og:type" content="website">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="assets/img/gerai.jpg">
<meta property="og:locale" content="id_ID">
<meta name="theme-color" content="#b32528">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;800&family=Poppins:ital,wght@0,600;1,700;1,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(sprite)s
<a class="skip" href="#main">Lewati ke konten</a>
<header class="top" id="top">
  <div class="wrap top__in">
    <a class="brand" href="#top" aria-label="Master Setrika Express Laundry, beranda"><img src="assets/img/logo.png" alt="Master Setrika Express Laundry"%(d_logo)s></a>
    <nav class="nav" id="nav" aria-label="Navigasi utama">
      <a href="#harga">Daftar Harga</a><a href="#expres">Expres</a><a href="#jam">Jam Buka</a><a href="#lokasi">Lokasi</a>
      <a class="nav__cta" href="%(wa)s" target="_blank" rel="noopener">%(i_wa)sWhatsApp</a>
    </nav>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="nav" aria-label="Buka menu">%(i_menu)s</button>
  </div>
</header>
<main id="main">
<section class="hero">
  <div class="wrap hero__in">
    <div class="hero__txt">
      <p class="kick">Express Laundry · Kota Cirebon</p>
      <h1>Dari cucian harian sampai <em>sofa &amp; helm.</em></h1>
      <p class="lead">Master Setrika melayani cuci, setrika, dan cuci lipat, lengkap dengan pilihan expres. Juga mencuci sepatu, stroller, sofa, springbed, karpet, gorden, tas, dan banyak lagi.</p>
      <p class="status" id="status" aria-live="polite">%(i_clock)s<span id="statusTxt">Buka setiap hari 07.30 – 18.00</span></p>
      <div class="hero__btns">
        <a class="btn btn--wa" href="%(wa)s" target="_blank" rel="noopener">%(i_wa)sPesan via WhatsApp</a>
        <a class="btn btn--ghost" href="#harga">Lihat Daftar Harga</a>
      </div>
    </div>
    <figure class="hero__ph">
      <img src="assets/img/gerai.jpg" alt="Tampak depan gerai Master Setrika dengan pintu kaca bertuliskan Master Setrika" fetchpriority="high"%(d_gerai)s>
      <figcaption>Gerai Master Setrika, %(street)s</figcaption>
    </figure>
  </div>
</section>

<section class="sec sec--yellow" id="expres">
  <div class="wrap">
    <p class="eyebrow">Layanan Expres</p>
    <h2>Butuh cepat? Pilih expres.</h2>
    <ul class="ex">%(express)s</ul>
    <p class="note">Harga sesuai flyer katalog resmi di WhatsApp Business. Untuk kepastian estimasi waktu, tanyakan langsung via WhatsApp.</p>
  </div>
</section>

<section class="sec" id="harga">
  <div class="wrap">
    <p class="eyebrow">Daftar Harga</p>
    <h2>Katalog layanan Master Setrika</h2>
    <p class="sub">Semua harga disalin dari katalog resmi di WhatsApp Business. Butuh item lain? Kirim pesan, tim Master Setrika akan menjawab.</p>
    <div class="tools">
      <div class="chips" role="group" aria-label="Filter kategori">%(chips)s</div>
      <label class="search">%(i_search)s<span class="sr">Cari layanan</span><input id="q" type="search" placeholder="Cari: sepatu, sofa, helm…" autocomplete="off"></label>
    </div>
    <div class="svcs" id="svcs">%(services)s</div>
    <p class="empty" id="empty" hidden>Layanan tidak ditemukan. <a href="%(wa)s" target="_blank" rel="noopener">Tanya via WhatsApp</a></p>
  </div>
</section>

<section class="sec sec--tint" id="jam">
  <div class="wrap two">
    <div>
      <p class="eyebrow">Jam Buka</p>
      <h2>Buka setiap hari</h2>
      <p class="sub">Senin sampai Minggu, 07.30 – 18.00 (WIB).</p>
      <ul class="hrs" id="hrs" data-hours='%(hours_json)s'>%(hours)s</ul>
    </div>
    <div class="info">
      <p class="eyebrow">Tentang Master Setrika</p>
      <h2>Express Laundry</h2>
      <p>Master Setrika menggunakan WhatsApp Business untuk melayani pesanan. Katalog resminya memuat %(nsvc)s jenis layanan: dari cuci setrika kiloan sampai perlengkapan rumah, tidur, dan aksesori.</p>
      <ul class="facts">
        <li>%(i_check)s<span>Pilihan expres 3 jam, 6 jam, dan 1 hari</span></li>
        <li>%(i_check)s<span>Layanan kiloan dan satuan</span></li>
        <li>%(i_check)s<span>Khusus baju bayi tersedia</span></li>
        <li>%(i_check)s<span>Pesan dan tanya langsung via WhatsApp</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec sec--red" id="lokasi">
  <div class="wrap loc">
    <div>
      <p class="eyebrow">Lokasi &amp; Kontak</p>
      <h2>Kunjungi atau hubungi kami</h2>
      <address class="addr">%(i_pin)s<span>%(addr)s</span></address>
      <div class="loc__btns">
        <a class="btn btn--yellow" href="%(view)s" target="_blank" rel="noopener">%(i_pin)sLihat Lokasi</a>
        <a class="btn btn--line" href="%(dir)s" target="_blank" rel="noopener">%(i_route)sPetunjuk Arah</a>
      </div>
      <ul class="contact">
        <li><a href="%(wa)s" target="_blank" rel="noopener">%(i_wa)s<span><strong>WhatsApp</strong>%(pd)s</span></a></li>
        <li><a href="%(tel)s">%(i_phone)s<span><strong>Telepon</strong>%(pd)s</span></a></li>
        <li><a href="%(ig)s" target="_blank" rel="noopener">%(i_ig)s<span><strong>Instagram</strong>@%(igu)s</span></a></li>
      </ul>
      <p class="note">Facebook: %(fb)s</p>
    </div>
    <div class="map"><iframe title="Peta lokasi Master Setrika" src="%(embed)s" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap foot__in">
    <div><img class="foot__logo" src="assets/img/logo.png" alt="Master Setrika Express Laundry" loading="lazy"%(d_logo)s><p class="foot__a">%(addr)s</p></div>
    <ul class="foot__l">
      <li><a href="#harga">Daftar Harga</a></li><li><a href="#expres">Expres</a></li><li><a href="#jam">Jam Buka</a></li><li><a href="#lokasi">Lokasi</a></li>
      <li><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="%(tel)s">Telepon</a></li>
      <li><a href="%(ig)s" target="_blank" rel="noopener">Instagram</a></li><li><a href="%(view)s" target="_blank" rel="noopener">Google Maps</a></li>
    </ul>
  </div>
  <p class="foot__c">&copy; <span id="yr">2026</span> Master Setrika Express Laundry. Harga dan jam buka bersumber dari profil &amp; katalog WhatsApp Business.</p>
</footer>
<a class="fab" href="%(wa)s" target="_blank" rel="noopener" aria-label="Chat WhatsApp Master Setrika">%(i_wa)s<span>Chat WhatsApp</span></a>
<script src="assets/js/main.js"></script>
</body>
</html>
"""

html = HTML % {
    "title": E(TITLE), "desc": E(DESC), "ld": json.dumps(ld, ensure_ascii=False), "sprite": sprite(),
    "wa": wa(), "view": MAPS_VIEW, "dir": MAPS_DIR, "embed": MAPS_EMBED, "tel": TEL, "ig": IG, "igu": E(C["ig"]),
    "pd": E(C["phone_display"]), "fb": E(C["fb_name"]), "addr": E(B["address"]), "street": E(B["street"]),
    "express": express_html(), "chips": chips_html(), "services": services_html(), "hours": hours_html(),
    "hours_json": json.dumps(D.HOURS), "nsvc": len(D.SERVICES),
    "d_logo": dims("logo.png"), "d_gerai": dims("gerai.jpg"),
    "i_wa": ic("wa"), "i_menu": ic("menu"), "i_clock": ic("clock"), "i_search": ic("search"), "i_check": ic("check"),
    "i_pin": ic("pin"), "i_route": ic("route"), "i_phone": ic("phone"), "i_ig": ic("ig"),
}
open("index.html", "w", encoding="utf-8").write(html)
open("robots.txt", "w").write("User-agent: *\nAllow: /\n")
print("index.html", len(html), "bytes")
