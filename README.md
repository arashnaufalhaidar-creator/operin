# Operin — Platform Jual Beli Barang Khusus Mahasiswa UI

Aplikasi web marketplace khusus mahasiswa Universitas Indonesia yang dibangun mengikuti dokumen `PRD.md` menggunakan **Python, Flask, SQLite, HTML (Jinja2), CSS, dan Vanilla JavaScript** — dirancang modular agar sangat mudah dipahami dan dimodifikasi secara manual oleh seluruh anggota tim.

## Cara Menjalankan Aplikasi

1. Pastikan Python 3 dan Flask sudah terpasang:
   ```bash
   pip install -r requirements.txt
   ```
2. Jalankan server lokal:
   ```bash
   python3 app.py
   ```
3. Buka browser di alamat:
   ```
   http://127.0.0.1:5000
   ```
4. Klik **Masuk dengan SSO** dan gunakan akun demo bawaan (`sarah.mahasiswa`, `sabyan.ui`, `mandayya.ui`, `oscar.haidar`, `chef.raka`) atau buat akun baru berdomain `@ui.ac.id`.

> **Catatan Transparansi Prototipe (PRD Bagian 10):**
> - **Login SSO UI**: berjalan dalam mode simulasi lokal (belum terhubung server CAS SSO UI nyata).
> - **Pembayaran QRIS**: berjalan dalam mode simulasi lokal dengan kode QR & timer hitung mundur (belum terhubung payment gateway nyata).
> - **Rekomendasi Untukmu (AI Recommend)**: menggunakan algoritma *rule-based activity scoring* di `services/recommendation.py` berdasarkan riwayat lihat, wishlist, keranjang, kategori, dan pencarian.

---

## Struktur Folder (Panduan Modifikasi Manual)

Setiap fitur dipisahkan ke file masing-masing sehingga mudah diedit tanpa saling bertabrakan:

```text
operin/
├── app.py                     # Entry point Flask & context processor global
├── config.py                  # Ubah kategori, kondisi barang, lokasi COD, alasan batal di sini
├── database.py                # Skema tabel SQLite & data awal (seed)
├── services/
│   └── recommendation.py      # Bobot skor rekomendasi produk & barang serupa
├── routes/                    # Logika backend dipisah per fitur (Flask Blueprint)
│   ├── auth.py                # Login SSO (simulasi), Buat Akun, Logout
│   ├── products.py            # Beranda, Jelajah, Autocomplete, Detail Produk, Jual Barang
│   ├── cart_wishlist.py       # Keranjang Belanja, Checkout, Beli Sekarang, Wishlist
│   ├── chat.py                # Daftar percakapan, pencarian, filter Beli/Jual, kirim pesan
│   ├── transactions.py        # Riwayat Transaksi, Detail, Pembayaran, Pembatalan, Penilaian
│   ├── notifications.py       # Notifikasi, filter kategori, tandai dibaca
│   ├── profile.py             # Profil Pengguna, Edit Profil, Barang Saya, Pengaturan, Laporan, Profil Penjual
│   └── help_faq.py            # Daftar pertanyaan & halaman FAQ / Pusat Bantuan
├── templates/                 # Tampilan HTML (Jinja2) — 1 file per halaman
│   ├── base.html              # Master layout (font Inter, Phosphor Icons, toast, modal laporan)
│   ├── components/            # Komponen ulang: navbar, footer, kartu produk, maskot biawak
│   └── *.html                 # 16 halaman utama sesuai PRD
└── static/
    ├── css/
    │   ├── variables.css      # Palet warna & token desain (ubah 1 tempat -> berubah semua)
    │   ├── base.css           # Tombol, kartu, badge, formulir, modal, toast
    │   ├── layout.css         # Navbar (full -> pill saat scroll), bottom nav mobile, footer
    │   └── pages.css          # Gaya spesifik per halaman
    ├── js/                    # Skrip interaksi modular (tanpa build tool / bundler)
    │   ├── main.js            # Global: scroll navbar, dropdown notif, modal, wishlist & cart AJAX
    │   ├── jelajah.js         # Filter panel & autocomplete pencarian
    │   ├── jual.js            # Wizard 3 tahap Jual Barang + preview foto & kartu
    │   ├── chat.js            # Pencarian/filter chat & kirim pesan AJAX
    │   ├── transaksi.js       # Modal pembatalan, metode QRIS/COD + timer, rating bintang
    │   └── profil.js          # Accordion FAQ, pencarian FAQ, toggle pengaturan, edit barang
    └── images/products/       # Ilustrasi SVG produk awal
```

## Tips Cepat Modifikasi

- **Mengubah warna / font / radius**: edit `static/css/variables.css`.
- **Menambah kategori atau lokasi COD kampus UI**: edit list `CATEGORIES` atau `COD_LOCATIONS` di `config.py`.
- **Mengubah bobot Rekomendasi Untukmu**: edit dictionary `ACTIVITY_WEIGHTS` di `services/recommendation.py`.
- **Mereset ulang basis data ke kondisi awal**: hapus file `operin.db` lalu jalankan kembali `python3 app.py`.

---

## Deploy Demo di Vercel (SQLite Temporary)

Aplikasi ini sudah dikonfigurasi agar dapat langsung dideploy ke **Vercel** (zero-config Flask dengan entry point `app.py`):

- **Deteksi Otomatis Vercel**: Saat variabel lingkungan `VERCEL` / `VERCEL_ENV` terdeteksi (atau filesystem proyek bersifat *read-only*), SQLite dan folder unggahan otomatis diarahkan ke direktori sementara `/tmp/operin/operin.db` dan `/tmp/operin/uploads/`.
- **Inisialisasi & Seed Otomatis**: Saat *cold start* atau ketika `/tmp` direset oleh Vercel, tabel dan data demo awal otomatis dibuat ulang tanpa error *read-only filesystem*.
- **Sifat Data Temporary**: Karena penyimpanan berada di `/tmp` serverless instance, perubahan data selama demo bersifat sementara (ephemeral) dan dapat kembali ke data seed awal saat instance baru dibuat.
- **Environment Variables Opsional**:
  - `OPERIN_SECRET_KEY`: kunci rahasia sesi Flask (disarankan diisi di Vercel Project Settings).
  - `OPERIN_USE_TMP_DB=1`: untuk menyimulasikan mode SQLite temporary (`/tmp`) saat pengujian lokal.
