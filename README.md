# Master Setrika Express Laundry — Website Resmi

Website statis (HTML + CSS + JS murni), tanpa backend. Upload ke cPanel `public_html`, Netlify, Vercel, atau GitHub Pages.

## Struktur
```
index.html          # hasil generate (jangan edit manual)
data.py             # SEMUA data: layanan & harga, jam buka, kontak, alamat
build.py            # generator: python3 build.py -> index.html (Pillow opsional untuk atribut ukuran gambar)
assets/css/style.css
assets/js/main.js   # navigasi mobile, filter + cari layanan, status buka/tutup (Asia/Jakarta)
assets/img/         # gerai.jpg, logo.png (putih transparan), p-*.jpg (foto produk per layanan dari flyer katalog)
robots.txt
```

## Cara ubah data
Edit `data.py` (harga di `SERVICES`, jam di `HOURS`, kontak di `CONTACT`), jalankan `python3 build.py`, upload ulang `index.html`.
Harga `None` otomatis tampil "Tanya harga".

## Deploy
- cPanel: upload isi folder ke `public_html/`.
- Netlify/Vercel: drag & drop folder.
- Setelah domain aktif: ubah `og:image` di `build.py` menjadi URL absolut, lalu build ulang.

## Belum terverifikasi
- Harga Springbed (350K/250K) dan Boneka (8 ukuran) dibaca dari thumbnail katalog yang kecil; mohon konfirmasi pemilik.
- Harga sepatu & springbed tertulis "25K/350K" di flyer; ditampilkan sebagai Rp 25.000 dst. (satuan sepatu tidak tertulis).
- Foto produk diambil dari flyer katalog WhatsApp (resolusi rendah); idealnya diganti foto asli hasil cucian dari pemilik.
- Foto gerai berasal dari foto profil WhatsApp (kecil); ganti dengan foto resolusi tinggi.
- Alamat tanpa nomor; pin Google Maps dibuat dari teks alamat, perlu dicek.
- Halaman Facebook "Master Setrika Kalitanjung": URL tidak terlihat.
- Tidak ada ulasan/rating di sumber, jadi bagian ulasan tidak dibuat.
