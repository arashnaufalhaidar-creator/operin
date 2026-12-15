"""
Konfigurasi pusat aplikasi Operin.
Ubah file ini jika ingin menambah kategori, lokasi COD, kondisi barang,
atau mengganti lokasi basis data dan folder unggahan.
"""

import os
import tempfile

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Deteksi lingkungan serverless / read-only filesystem (seperti Vercel)
IS_VERCEL = bool(os.environ.get("VERCEL") or os.environ.get("VERCEL_ENV"))
FORCE_TMP_STORAGE = os.environ.get("OPERIN_USE_TMP_DB", "").lower() in ("1", "true", "yes")
USE_TMP_STORAGE = IS_VERCEL or FORCE_TMP_STORAGE or not os.access(BASE_DIR, os.W_OK)

TMP_STORAGE_DIR = os.path.join(tempfile.gettempdir(), "operin")
BUNDLED_DATABASE_PATH = os.path.join(BASE_DIR, "operin.db")

# Kunci rahasia sesi Flask (ganti dengan environment variable saat produksi)
SECRET_KEY = os.environ.get("OPERIN_SECRET_KEY", "operin-ui-dev-secret-key-2026")

# Lokasi file SQLite dan folder upload foto produk
# Pada Vercel (filesystem read-only), penyimpanan sementara diarahkan ke /tmp/operin
DATABASE_PATH = os.environ.get("OPERIN_DATABASE_PATH") or (
    os.path.join(TMP_STORAGE_DIR, "operin.db")
    if USE_TMP_STORAGE
    else BUNDLED_DATABASE_PATH
)
UPLOAD_FOLDER = os.environ.get("OPERIN_UPLOAD_FOLDER") or (
    os.path.join(TMP_STORAGE_DIR, "uploads")
    if USE_TMP_STORAGE
    else os.path.join(BASE_DIR, "static", "uploads")
)
MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 MB maks total unggahan
ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}

# Daftar kategori resmi sesuai PRD Bagian 3.1.c
CATEGORIES = [
    {"slug": "Perabot", "label": "Perabot", "icon": "ph-chair"},
    {"slug": "Elektronik", "label": "Elektronik", "icon": "ph-laptop"},
    {"slug": "Dapur & Kebersihan", "label": "Dapur & Kebersihan", "icon": "ph-cooking-pot"},
    {"slug": "Fashion", "label": "Fashion", "icon": "ph-t-shirt"},
    {"slug": "Kecantikan", "label": "Kecantikan", "icon": "ph-sparkle"},
    {"slug": "Buku & Alat Kuliah", "label": "Buku & Alat Kuliah", "icon": "ph-books"},
    {"slug": "Olahraga & Hobi", "label": "Olahraga & Hobi", "icon": "ph-basketball"},
]

# Pilihan kondisi barang sesuai PRD & Mockup
CONDITIONS = [
    "Seperti baru",
    "Bekas, layak pakai",
    "Ada kekurangan",
]

# Pilihan masa pemakaian untuk filter Jelajah & form Jual Barang
USAGE_DURATIONS = [
    "< 3 bulan",
    "3–6 bulan",
    "6–12 bulan",
    "> 1 tahun",
]

# Lokasi COD / Fakultas populer di Universitas Indonesia
COD_LOCATIONS = [
    "Fasilkom",
    "FISIP",
    "Balairung",
    "Perpustakaan Pusat UI (Crystal of Knowledge)",
    "Asrama UI",
    "Stasiun UI",
    "Stasiun Pocin (Pondok Cina)",
    "FEB",
    "FT",
    "FH",
    "FMIPA",
    "FIB",
]

# Alasan pembatalan pesanan sesuai PRD Bagian 3.17.3
CANCEL_REASONS = [
    "Berubah pikiran",
    "Salah pilih metode bayar",
    "Ingin ganti barang",
    "Lainnya",
]
