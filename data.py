# -*- coding: utf-8 -*-
"""Semua data MASTER SETRIKA. Bersumber dari profil + katalog WhatsApp Business (video referensi).
Kosongkan nilai = tidak ditampilkan."""

BUSINESS = {
    "name": "Master Setrika",
    "tagline": "Express Laundry",
    "category": "Laundry",
    "address": "Jl. Pelandakan, Kota Cirebon, Jawa Barat 45143, Indonesia",
    "street": "Jl. Pelandakan",
    "locality": "Kota Cirebon",
    "region": "Jawa Barat",
    "postal": "45143",
}

CONTACT = {
    "wa": "6281286937992",          # +62 812-8693-7992 (WhatsApp Business)
    "phone": "+6281286937992",       # nomor yang sama (tombol Suara di WhatsApp)
    "phone_display": "+62 812-8693-7992",
    "ig": "mastersetrika",           # @mastersetrika
    "fb_name": "Master Setrika Kalitanjung",  # halaman Facebook (URL tidak terlihat di sumber)
}

# 0=Minggu ... 6=Sabtu. Seluruh hari 07.30-18.00 (terbaca di profil WhatsApp Business)
HOURS = {str(d): ["07:30", "18:00"] for d in range(7)}
DAYS = [("1", "Senin"), ("2", "Selasa"), ("3", "Rabu"), ("4", "Kamis"), ("5", "Jumat"), ("6", "Sabtu"), ("0", "Minggu")]

MAPS_QUERY = "Master Setrika Laundry, Jl. Pelandakan, Kota Cirebon, Jawa Barat 45143"

GROUPS = [("all", "Semua"), ("pakaian", "Pakaian"), ("sepatu", "Sepatu & Bayi"), ("rumah", "Rumah"),
          ("tidur", "Perlengkapan Tidur"), ("aksesori", "Tas, Helm & Boneka")]

# rows: (label, harga, satuan). harga None = tidak terbaca di sumber -> "Tanya harga"
SERVICES = [
    {"name": "Setrika", "img": "p-setrika.jpg", "group": "pakaian", "icon": "iron", "rows": [
        ("Reguler 2 hari", "5.000", "/kg"), ("Expres 1 hari", "8.500", "/kg"), ("Satuan", "8.000", "/pcs"),
        ("Baju bayi 2 hari", "5.500", "/kg"), ("Expres 6 jam", "10.000", "/kg")]},
    {"name": "Cuci Setrika", "img": "p-cuci-setrika.jpg", "group": "pakaian", "icon": "wash", "rows": [
        ("Reguler", "7.000", "/kg"), ("Satuan", "10.000", "/pcs"), ("Baju bayi", "8.000", "/kg"),
        ("Expres 3 jam", "12.000", "/kg"), ("Expres 6 jam", "10.000", "/kg"), ("Expres 1 hari", "8.500", "/kg")]},
    {"name": "Cuci Lipat", "img": "p-cuci-lipat.jpg", "group": "pakaian", "icon": "fold", "rows": [
        ("Reguler", "5.000", "/kg"), ("Satuan", "10.000", "/pcs"), ("Baju bayi", "7.000", "/kg"),
        ("Expres 6 jam", "9.000", "/kg"), ("Expres 1 hari", "8.500", "/kg")]},
    {"name": "Sepatu (Shoes Cleaning)", "img": "p-sepatu.jpg", "group": "sepatu", "icon": "shoe", "rows": [
        ("Fast Cleaning", "25.000", ""), ("Deep Cleaning", "40.000", ""), ("Sepatu Anak", "20.000", ""),
        ("Sandal", "15.000", ""), ("Boots Trail", "70.000", "")],
     "note": "Di flyer tertulis 25K, 40K, 20K, 15K, 70K."},
    {"name": "Stroller", "img": "p-stroller.jpg", "group": "sepatu", "icon": "stroller", "rows": [
        ("Standar", "35.000", "/pcs"), ("Besar", "40.000", "/pcs")]},
    {"name": "Sofa", "img": "p-sofa.jpg", "group": "rumah", "icon": "sofa", "rows": [("1 Seater", "50.000", "")],
     "note": "Harga berlaku untuk kelipatan seater."},
    {"name": "Karpet", "img": "p-karpet.jpg", "group": "rumah", "icon": "rug", "rows": [
        ("Tipis", "12.000", "/m"), ("Standar", "15.000", "/m"), ("Bulu", "60.000", "/pcs"), ("Tikar", "25.000", "/pcs")]},
    {"name": "Gorden", "img": "p-gorden.jpg", "group": "rumah", "icon": "curtain", "rows": [("Rempel", "8.500", "/kg")]},
    {"name": "Springbed", "img": "p-springbed.jpg", "group": "tidur", "icon": "bed", "rows": [("Besar", "350.000", ""), ("Sedang", "250.000", "")],
     "note": "Di flyer tertulis 350K dan 250K."},
    {"name": "Kasur", "img": "p-kasur.jpg", "group": "tidur", "icon": "bed", "rows": [
        ("Busa Kecil", "35.000", "/pcs"), ("Busa Sedang", "50.000", "/pcs"), ("Busa Besar", "60.000", "/pcs"),
        ("Bulu", "60.000", "/pcs"), ("Palembang", "60.000", "/pcs")]},
    {"name": "Selimut", "img": "p-selimut.jpg", "group": "tidur", "icon": "blanket", "rows": [
        ("Kecil 1", "8.000", "/pcs"), ("Kecil 2", "10.000", "/pcs"), ("Kecil 3", "13.000", "/pcs"),
        ("Sedang", "15.000", "/pcs"), ("Besar", "20.000", "/pcs"), ("Besar Tebal", "35.000", "/pcs")]},
    {"name": "Bantal", "img": "p-bantal.jpg", "group": "tidur", "icon": "pillow", "rows": [
        ("Kecil", "8.000", "/pcs"), ("Standar", "10.000", "/pcs"), ("Sedang", "15.000", "/pcs"),
        ("Besar", "20.000", "/pcs"), ("Putih", "20.000", "/pcs")]},
    {"name": "Bed Cover", "img": "p-bed-cover.jpg", "group": "tidur", "icon": "blanket", "rows": [
        ("Kecil", "15.000", "/pcs"), ("Sedang", "20.000", "/pcs"), ("Besar", "25.000", "/pcs"),
        ("Besar Tebal", "30.000", "/pcs")]},
    {"name": "Tas", "img": "p-tas.jpg", "group": "aksesori", "icon": "bag", "rows": [
        ("Kecil", "8.000", "/pcs"), ("Standar", "10.000", "/pcs"), ("Sedang", "15.000", "/pcs"),
        ("Besar", "20.000", "/pcs"), ("Ransel besar", "25.000", "/pcs")]},
    {"name": "Leather Bag", "img": "p-leather-bag.jpg", "group": "aksesori", "icon": "bag", "rows": [
        ("Standar", "25.000", "/pcs"), ("Sedang", "35.000", "/pcs"), ("Besar", "50.000", "/pcs")]},
    {"name": "Helm", "img": "p-helm.jpg", "group": "aksesori", "icon": "helmet", "rows": [
        ("Full face", "35.000", "/pcs"), ("Half face", "25.000", "/pcs")]},
    {"name": "Boneka", "img": "p-boneka.jpg", "group": "aksesori", "icon": "bear", "rows": [
        ("Kecil 1", "5.000", "/pcs"), ("Kecil 2", "8.000", "/pcs"), ("Kecil 3", "10.000", "/pcs"),
        ("Sedang 1", "15.000", "/pcs"), ("Sedang 2", "20.000", "/pcs"),
        ("Besar 1", "25.000", "/pcs"), ("Besar 2", "30.000", "/pcs"), ("Besar 3", "35.000", "/pcs")],
     "note": "Harga dibaca dari thumbnail katalog (kecil); mohon konfirmasi pemilik."},
]

EXPRESS = [  # dirangkum dari flyer: layanan expres (satuan /kg)
    ("3 jam", "Cuci Setrika", "12.000"),
    ("6 jam", "Setrika", "10.000"),
    ("6 jam", "Cuci Setrika", "10.000"),
    ("6 jam", "Cuci Lipat", "9.000"),
    ("1 hari", "Setrika · Cuci Setrika · Cuci Lipat", "8.500"),
]
