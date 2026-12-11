"""
Route FAQ / Pusat Bantuan (PRD Bagian 3.16).
"""

from flask import Blueprint, render_template

help_faq_bp = Blueprint("help_faq", __name__)

# Data FAQ terstruktur agar mudah ditambah atau diubah secara manual
FAQ_CATEGORIES = [
    {
        "title": "Akun dan Keanggotaan",
        "icon": "ph-user-circle",
        "questions": [
            {
                "q": "Siapa saja yang dapat menggunakan Operin?",
                "a": "Operin dirancang khusus bagi mahasiswa dan sivitas akademika Universitas Indonesia. Akses akun menggunakan email resmi @ui.ac.id atau akun SSO UI (pada prototipe lokal ini menggunakan simulasi SSO UI).",
            },
            {
                "q": "Bagaimana cara masuk ke akun Operin?",
                "a": "Buka halaman Login lalu pilih tombol Masuk dengan SSO menggunakan username/email UI kamu, atau buat akun baru melalui tombol Buat Akun.",
            },
            {
                "q": "Bagaimana cara mengubah nama, bio, atau foto profil?",
                "a": "Masuk ke halaman Profil, klik tombol Edit Profil di kanan atas banner biru, ubah data yang diinginkan, lalu klik Simpan Perubahan.",
            },
        ],
    },
    {
        "title": "Pembelian Barang",
        "icon": "ph-shopping-bag",
        "questions": [
            {
                "q": "Bagaimana cara mencari barang dengan cepat di Operin?",
                "a": "Gunakan menu Jelajah Barang, ketik kata kunci pada kolom pencarian (tersedia autocomplete otomatis), lalu gunakan tombol Filter untuk menyaring berdasarkan kategori, harga, kondisi, masa pemakaian, dan lokasi COD fakultas.",
            },
            {
                "q": "Apa perbedaan Wishlist dan Keranjang Belanja?",
                "a": "Wishlist digunakan untuk menyimpan barang yang masih dipertimbangkan atau disukai untuk dilihat lagi nanti. Keranjang Belanja digunakan untuk mengumpulkan barang yang sudah siap dibeli dan dilanjutkan ke Checkout.",
            },
            {
                "q": "Metode pembayaran apa saja yang tersedia?",
                "a": "Operin mendukung metode QRIS (saat ini berjalan dalam mode simulasi prototipe) dan COD (Cash on Delivery) untuk pembayaran langsung saat bertemu di lingkungan kampus UI.",
            },
        ],
    },
    {
        "title": "Penjualan Barang",
        "icon": "ph-tag",
        "questions": [
            {
                "q": "Bagaimana cara memasang iklan barang untuk dijual?",
                "a": "Buka menu Jual Barang. Ikuti 3 tahap mudah: (1) Unggah maksimal 5 foto serta isi judul, kategori, dan kondisi; (2) Lengkapi deskripsi, harga jual, dan lokasi COD; (3) Periksa pratinjau kartu produk lalu klik Publikasikan Barang.",
            },
            {
                "q": "Bagaimana cara berkomunikasi dengan calon pembeli?",
                "a": "Seluruh pesan masuk dari calon pembeli tampil di menu Chat. Kamu bisa menyaring percakapan Jual/Beli dan menyepakati jadwal serta lokasi COD secara aman.",
            },
        ],
    },
    {
        "title": "Transaksi dan Keamanan",
        "icon": "ph-shield-check",
        "questions": [
            {
                "q": "Apa arti setiap status pada halaman Transaksi?",
                "a": "Menunggu Pembayaran berarti pesanan sudah dibuat dan menunggu konfirmasi pembayaran; Diproses berarti penjual sedang menyiapkan barang atau menunggu pertemuan COD; Selesai berarti barang sudah diterima; Dibatalkan berarti transaksi tidak dilanjutkan.",
            },
            {
                "q": "Bagaimana langkah aman saat bertransaksi COD di kampus UI?",
                "a": "Selalu tentukan titik temu di tempat ramai di area kampus seperti Balairung, Perpustakaan Pusat UI (Crystal of Knowledge), Fasilkom, FISIP, atau Stasiun UI pada jam aktif kuliah, serta periksa kondisi fisik barang sebelum membayar.",
            },
            {
                "q": "Bagaimana jika menemukan akun atau barang yang mencurigakan?",
                "a": "Gunakan tombol Laporkan pada halaman Detail Produk, Profil Penjual, atau di halaman Pusat Bantuan & Keamanan agar tim Operin dapat segera menindaklanjuti.",
            },
        ],
    },
]


@help_faq_bp.route("/faq")
def faq_page():
    """Halaman FAQ / Pusat Bantuan dengan tampilan accordion interaktif."""
    return render_template("faq.html", faq_categories=FAQ_CATEGORIES)
