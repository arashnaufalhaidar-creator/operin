"""
Lapisan basis data SQLite untuk Operin.
Berisi inisialisasi skema tabel, helper koneksi, serta data awal (seed)
agar aplikasi langsung siap dipakai dan diuji.
"""

import os
import shutil
import sqlite3
import threading
import uuid
from datetime import datetime, timedelta
from flask import g
from werkzeug.security import generate_password_hash

import config

_init_lock = threading.Lock()
_initialized_db_path = None


def _connect(db_path=None):
    """Membuka koneksi SQLite dengan pragma foreign_keys dan busy_timeout."""
    target_path = db_path or config.DATABASE_PATH
    conn = sqlite3.connect(target_path, timeout=15.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 5000")
    return conn


def _prepare_storage():
    """
    Menyiapkan direktori SQLite & upload.
    Saat mode temporary storage (Vercel /tmp), menyalin basis data seed bawaan
    jika tersedia dan file temporary belum dibuat.
    """
    db_path = os.path.abspath(config.DATABASE_PATH)
    db_dir = os.path.dirname(db_path)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    os.makedirs(config.UPLOAD_FOLDER, exist_ok=True)

    if config.USE_TMP_STORAGE and not os.path.exists(db_path):
        bundled_path = os.path.abspath(config.BUNDLED_DATABASE_PATH)
        if os.path.isfile(bundled_path) and bundled_path != db_path:
            tmp_copy = os.path.join(db_dir, f".operin-init-{uuid.uuid4().hex}.db")
            try:
                shutil.copyfile(bundled_path, tmp_copy)
                os.chmod(tmp_copy, 0o644)
                os.replace(tmp_copy, db_path)
            except OSError:
                if os.path.exists(tmp_copy):
                    try:
                        os.remove(tmp_copy)
                    except OSError:
                        pass


def _remove_db_files(db_path):
    """Menghapus file SQLite beserta sidecar WAL/SHM saat pemulihan DB temporary."""
    for suffix in ("", "-wal", "-shm"):
        candidate = f"{db_path}{suffix}"
        if os.path.exists(candidate):
            try:
                os.remove(candidate)
            except OSError:
                pass


def ensure_db_ready():
    """
    Memastikan basis data SQLite sudah terinisialisasi sebelum query dijalankan.
    Aman terhadap cold start maupun pembersihan direktori /tmp di Vercel.
    """
    global _initialized_db_path
    db_path = os.path.abspath(config.DATABASE_PATH)
    if _initialized_db_path == db_path and os.path.exists(db_path):
        return
    with _init_lock:
        if _initialized_db_path == db_path and os.path.exists(db_path):
            return
        _init_db_unlocked()
        _initialized_db_path = db_path


def get_db():
    """Membuka koneksi SQLite per-request dengan Row factory (akses kolom via nama)."""
    ensure_db_ready()
    if "db" not in g:
        g.db = _connect()
    return g.db


def close_db(e=None):
    """Menutup koneksi SQLite setelah request selesai."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Membuat seluruh tabel SQLite jika belum ada dan mengisi data awal bila kosong."""
    global _initialized_db_path
    with _init_lock:
        _init_db_unlocked()
        _initialized_db_path = os.path.abspath(config.DATABASE_PATH)


def _init_db_unlocked():
    """Implementasi internal inisialisasi SQLite (dipanggil di bawah _init_lock)."""
    _prepare_storage()
    db_path = os.path.abspath(config.DATABASE_PATH)

    try:
        _apply_schema_and_seed(db_path)
    except sqlite3.DatabaseError:
        if not config.USE_TMP_STORAGE:
            raise
        # Jika salinan temporary rusak/tidak lengkap, buat ulang bersih di /tmp
        _remove_db_files(db_path)
        _apply_schema_and_seed(db_path)


def _apply_schema_and_seed(db_path):
    """Menerapkan skema tabel SQLite dan mengisi seed awal jika tabel users masih kosong."""
    conn = _connect(db_path)
    try:
        try:
            conn.execute("PRAGMA journal_mode = WAL")
        except sqlite3.OperationalError:
            pass

        conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            npm TEXT NOT NULL,
            faculty TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT DEFAULT '0812-3456-7890',
            bio TEXT DEFAULT '',
            avatar_color TEXT DEFAULT '#4A85F6',
            avatar_url TEXT DEFAULT '',
            password_hash TEXT NOT NULL,
            is_verified INTEGER DEFAULT 1,
            ktp_verified INTEGER DEFAULT 1,
            member_since TEXT DEFAULT '2025',
            rating REAL DEFAULT 4.8,
            setting_chat_notif INTEGER DEFAULT 1,
            setting_profile_public INTEGER DEFAULT 1,
            setting_show_phone INTEGER DEFAULT 0,
            setting_qris INTEGER DEFAULT 1,
            setting_cod INTEGER DEFAULT 1,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            seller_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            price INTEGER NOT NULL,
            category TEXT NOT NULL,
            condition TEXT NOT NULL,
            usage_duration TEXT DEFAULT '3–6 bulan',
            cod_location TEXT NOT NULL,
            transaction_type TEXT DEFAULT 'Jual',
            description TEXT NOT NULL,
            image_url TEXT NOT NULL,
            status TEXT DEFAULT 'Tersedia',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (seller_id) REFERENCES users (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS product_photos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            image_url TEXT NOT NULL,
            sort_order INTEGER DEFAULT 0,
            FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS cart_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER DEFAULT 1,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(user_id, product_id),
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS wishlist_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(user_id, product_id),
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            buyer_id INTEGER NOT NULL,
            seller_id INTEGER NOT NULL,
            product_id INTEGER,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (buyer_id) REFERENCES users (id) ON DELETE CASCADE,
            FOREIGN KEY (seller_id) REFERENCES users (id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            sender_id INTEGER NOT NULL,
            body TEXT NOT NULL,
            sent_time TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id) REFERENCES conversations (id) ON DELETE CASCADE,
            FOREIGN KEY (sender_id) REFERENCES users (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_code TEXT UNIQUE NOT NULL,
            buyer_id INTEGER NOT NULL,
            seller_id INTEGER NOT NULL,
            product_id INTEGER,
            product_title TEXT NOT NULL,
            product_image TEXT NOT NULL,
            quantity INTEGER DEFAULT 1,
            total_price INTEGER NOT NULL,
            payment_method TEXT DEFAULT 'QRIS',
            status TEXT DEFAULT 'Menunggu Pembayaran',
            display_date TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (buyer_id) REFERENCES users (id) ON DELETE CASCADE,
            FOREIGN KEY (seller_id) REFERENCES users (id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE SET NULL
        );

        CREATE TABLE IF NOT EXISTS order_cancellations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER UNIQUE NOT NULL,
            reason TEXT NOT NULL,
            cancelled_at TEXT NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER UNIQUE NOT NULL,
            reviewer_id INTEGER NOT NULL,
            seller_id INTEGER NOT NULL,
            product_id INTEGER,
            rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
            comment TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (order_id) REFERENCES orders (id) ON DELETE CASCADE,
            FOREIGN KEY (reviewer_id) REFERENCES users (id) ON DELETE CASCADE,
            FOREIGN KEY (seller_id) REFERENCES users (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            category TEXT NOT NULL,
            title TEXT NOT NULL,
            summary TEXT NOT NULL,
            target_url TEXT DEFAULT '/beranda',
            image_url TEXT DEFAULT '',
            is_read INTEGER DEFAULT 0,
            time_label TEXT DEFAULT 'Baru saja',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS user_activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            activity_type TEXT NOT NULL,
            product_id INTEGER,
            category TEXT,
            seller_id INTEGER,
            keyword TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reporter_id INTEGER NOT NULL,
            target_type TEXT NOT NULL,
            target_label TEXT NOT NULL,
            reason TEXT NOT NULL,
            details TEXT DEFAULT '',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (reporter_id) REFERENCES users (id) ON DELETE CASCADE
        );
        """
        )

        # Cek apakah sudah ada data user; jika kosong, isi seed data sesuai mockup
        user_count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if user_count == 0:
            _seed_initial_data(conn)

        conn.commit()
    finally:
        conn.close()


def _seed_initial_data(conn):
    """Mengisi data pengguna, produk, percakapan, transaksi, dan notifikasi awal sesuai PRD & screenshot."""
    pw = generate_password_hash("operin2026")

    users_seed = [
        (
            "sarah.mahasiswa",
            "Sarah Mahasiswa",
            "2106xxxxxx",
            "Fakultas Ilmu Komputer 2021",
            "sarah.mahasiswa@ui.ac.id",
            "0812-8899-2106",
            "Mahasiswa Ilmu Komputer yang hobi ngoding dan jualan barang bekas berkualitas.",
            "#14213D",
            4.9,
        ),
        (
            "sabyan.ui",
            "Sabyan",
            "2206112233",
            "Fakultas Ekonomi dan Bisnis 2022",
            "sabyan@ui.ac.id",
            "0813-2211-4455",
            "Jual barang kos dan perlengkapan kuliah terawat. Siap COD area Balairung & Stasiun UI.",
            "#4A85F6",
            4.9,
        ),
        (
            "mandayya.ui",
            "Mandayya",
            "2106445566",
            "Fakultas Ilmu Sosial dan Ilmu Politik 2021",
            "mandayya@ui.ac.id",
            "0857-9087-1234",
            "Decluttering barang kuliah, gadget, dan fashion kampus.",
            "#E0A96D",
            4.8,
        ),
        (
            "oscar.haidar",
            "Oscar Haidar",
            "2306778899",
            "Fakultas Teknik 2023",
            "oscar.haidar@ui.ac.id",
            "0821-7766-5544",
            "Anak Asrama UI, jual perlengkapan kamar dan elektronik kecil.",
            "#D73266",
            4.7,
        ),
        (
            "chef.raka",
            "Chef Raka",
            "2206334455",
            "Fakultas Kesehatan Masyarakat 2022",
            "raka.putra@ui.ac.id",
            "0819-3344-8877",
            "Hobi masak di kos, jual alat dapur dan kebutuhan rumah tangga kos.",
            "#2D6A4F",
            4.9,
        ),
    ]

    conn.executemany(
        """
        INSERT INTO users (username, full_name, npm, faculty, email, phone, bio, avatar_color, rating, password_hash)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [(*u, pw) for u in users_seed],
    )

    # 12 produk utama dari screenshot Beranda & Jelajah + produk dari Transaksi/Chat
    now = datetime.now()
    products_seed = [
        # (seller_id, title, price, category, condition, usage, cod_location, desc, img)
        (
            2,
            "Tas Ransel Kanvas",
            90000,
            "Fashion",
            "Bekas, layak pakai",
            "6–12 bulan",
            "Fasilkom",
            "Tas ransel kanvas warna netral muat laptop hingga 15 inci. Resleting masih sangat lancar, cocok untuk kuliah harian di UI.",
            "/static/images/products/tas-ransel.svg",
        ),
        (
            5,
            "Alat Pel & Sapu Set",
            40000,
            "Dapur & Kebersihan",
            "Bekas, layak pakai",
            "3–6 bulan",
            "Stasiun Pocin (Pondok Cina)",
            "Set sapu, pengki, dan kain pel gagang panjang. Baru dipakai satu semester di kos Pocin, masih bersih dan kokoh.",
            "/static/images/products/alat-pel.svg",
        ),
        (
            2,
            "Sepatu Lari Running",
            220000,
            "Olahraga & Hobi",
            "Seperti baru",
            "< 3 bulan",
            "Balairung",
            "Sepatu lari ukuran 42, sol empuk dan ringan. Baru dipakai 3 kali jogging di Stadion UI, lengkap dengan boks.",
            "/static/images/products/sepatu-lari.svg",
        ),
        (
            3,
            "Raket Badminton Yonex",
            180000,
            "Olahraga & Hobi",
            "Bekas, layak pakai",
            "6–12 bulan",
            "Stasiun UI",
            "Raket badminton Yonex original tarikan senar 26 lbs. Grip baru diganti, siap langsung dipakai mabar di GOR.",
            "/static/images/products/raket-badminton.svg",
        ),
        (
            3,
            "Skincare Set Lokal",
            95000,
            "Kecantikan",
            "Seperti baru",
            "< 3 bulan",
            "FISIP",
            "Paket facial wash, toner, dan moisturizer brand lokal. Masih tersegel sebagian, expired masih panjang (2028).",
            "/static/images/products/skincare-set.svg",
        ),
        (
            5,
            "Set Alat Masak Mini",
            85000,
            "Dapur & Kebersihan",
            "Bekas, layak pakai",
            "3–6 bulan",
            "Asrama UI",
            "Panci listrik mini + spatula silikon + teflon kecil anti lengket. Praktis banget buat anak kos dan penghuni Asrama UI.",
            "/static/images/products/alat-masak.svg",
        ),
        (
            3,
            "Jaket Himpunan FISIP",
            100000,
            "Fashion",
            "Seperti baru",
            "< 3 bulan",
            "FISIP",
            "Jaket bahan drill nyaman ukuran L. Jarang dipakai, warna masih pekat dan tidak ada noda.",
            "/static/images/products/jaket-fisip.svg",
        ),
        (
            2,
            "Meja Belajar Lipat",
            75000,
            "Perabot",
            "Bekas, layak pakai",
            "6–12 bulan",
            "Balairung",
            "Meja belajar lipat kayu ringan dengan slot tablet/HP dan cup holder. Kaki stabil dan mudah disimpan di kos.",
            "/static/images/products/meja-lipat.svg",
        ),
        (
            1,
            "Buku Kalkulus Purcell",
            50000,
            "Buku & Alat Kuliah",
            "Bekas, layak pakai",
            "> 1 tahun",
            "Perpustakaan Pusat UI (Crystal of Knowledge)",
            "Buku Kalkulus Edisi 9 Jilid 1 oleh Purcell & Varberg. Ada beberapa catatan pensil rapi yang sangat membantu belajar UTS/UAS.",
            "/static/images/products/buku-kalkulus.svg",
        ),
        (
            5,
            "Kompor Listrik 2 Tungku",
            120000,
            "Elektronik",
            "Bekas, layak pakai",
            "6–12 bulan",
            "Stasiun Pocin (Pondok Cina)",
            "Kompor listrik 2 tungku pemanas cepat dengan tombol pengatur suhu. Hemat ruang dan aman untuk kamar kos.",
            "/static/images/products/kompor-listrik.svg",
        ),
        (
            4,
            "Kasur Lipat Single",
            150000,
            "Perabot",
            "Seperti baru",
            "3–6 bulan",
            "Asrama UI",
            "Kasur lipat busa tebal 10 cm ukuran 90x200 cm. Sarung sudah dicuci bersih, nyaman dan gampang dibawa.",
            "/static/images/products/kasur-lipat.svg",
        ),
        (
            1,
            "Kipas Angin Mini Portable",
            45000,
            "Elektronik",
            "Bekas, layak pakai",
            "3–6 bulan",
            "Fasilkom",
            "Kipas angin meja USB rechargeable dengan 3 tingkat kecepatan. Baterai awet hingga 6 jam, cocok dibawa ke ruang baca.",
            "/static/images/products/kipas-mini.svg",
        ),
        # Produk tambahan untuk mendukung skenario Chat, Transaksi, dan Barang Saya milik Sarah
        (
            3,
            "MacBook Air M1",
            8000000,
            "Elektronik",
            "Seperti baru",
            "6–12 bulan",
            "Fasilkom",
            "MacBook Air M1 8GB/256GB Space Gray. Battery health 94%, mulus tanpa dent, lengkap dengan charger original dan dus.",
            "/static/images/products/macbook-air.svg",
        ),
        (
            4,
            "Sprei & Bedcover",
            100000,
            "Perabot",
            "Seperti baru",
            "< 3 bulan",
            "Asrama UI",
            "Set sprei ukuran single + sarung bantal + bedcover katun jepang lembut. Sudah dicuci wangi siap pakai.",
            "/static/images/products/sprei-bedcover.svg",
        ),
        (
            1,
            "Keyboard Mekanikal 65%",
            320000,
            "Elektronik",
            "Seperti baru",
            "3–6 bulan",
            "Fasilkom",
            "Keyboard mechanical compact 65% switch brown tactile, cocok buat ngoding dan nugas. Kabel Type-C detachable.",
            "/static/images/products/keyboard-mech.svg",
        ),
        (
            1,
            "Stand Laptop Aluminium",
            65000,
            "Buku & Alat Kuliah",
            "Seperti baru",
            "< 3 bulan",
            "Perpustakaan Pusat UI (Crystal of Knowledge)",
            "Stand laptop aluminium lipat ergonomis dengan pouch kain. Ringan masuk tas kuliah.",
            "/static/images/products/stand-laptop.svg",
        ),
    ]

    for idx, p in enumerate(products_seed):
        created = (now - timedelta(hours=idx * 5)).strftime("%Y-%m-%d %H:%M:%S")
        cur = conn.execute(
            """
            INSERT INTO products
            (seller_id, title, price, category, condition, usage_duration, cod_location, description, image_url, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (*p, created),
        )
        prod_id = cur.lastrowid
        # Tambahkan 3 entri foto untuk galeri Detail Produk
        conn.execute(
            "INSERT INTO product_photos (product_id, image_url, sort_order) VALUES (?, ?, 0)",
            (prod_id, p[8]),
        )
        conn.execute(
            "INSERT INTO product_photos (product_id, image_url, sort_order) VALUES (?, ?, 1)",
            (prod_id, p[8]),
        )
        conn.execute(
            "INSERT INTO product_photos (product_id, image_url, sort_order) VALUES (?, ?, 2)",
            (prod_id, p[8]),
        )

    # Seed percakapan Chat sesuai screenshot chat.png
    convs_seed = [
        (1, 2, 8, [("09.12", 2, "Halo, meja belajarnya masih ada?"), ("09.14", 1, "Masih ada kok"), ("09.18", 2, "Aku bawa uang pas")]),
        (1, 3, 13, [("13.00", 1, "Kak, MacBook Air M1-nya bisa COD di Fasilkom besok?"), ("13.05", 1, "Siap, nanti aku kirim ya")]),
        (1, 4, 14, [("08.50", 1, "Halo, sprei & bedcover-nya ready ya?"), ("08.56", 4, "Sudah dicuci dan wangi")]),
        (1, 5, 6, [("10.15", 1, "Set alat masaknya semua lengkap kan kak?"), ("10.20", 5, "Alat masaknya masih lengkap kok")]),
    ]

    for buyer_id, seller_id, product_id, msgs in convs_seed:
        cur = conn.execute(
            "INSERT INTO conversations (buyer_id, seller_id, product_id) VALUES (?, ?, ?)",
            (buyer_id, seller_id, product_id),
        )
        conv_id = cur.lastrowid
        for sent_time, sender_id, body in msgs:
            conn.execute(
                "INSERT INTO messages (conversation_id, sender_id, body, sent_time) VALUES (?, ?, ?, ?)",
                (conv_id, sender_id, body, sent_time),
            )

    # Seed 6 Transaksi sesuai screenshot transaksi.png & detail-transaksi.png
    orders_seed = [
        ("#ORD-20261028-001", 1, 3, 13, "MacBook Air M1", "/static/images/products/macbook-air.svg", 1, 8000000, "QRIS", "Menunggu Pembayaran", "28 Okt 2026"),
        ("#ORD-20261024-002", 1, 4, 14, "Sprei & Bedcover", "/static/images/products/sprei-bedcover.svg", 1, 100000, "COD", "Diproses", "24 Okt 2026"),
        ("#ORD-20261022-003", 1, 5, 6, "Set Alat Masak Mini", "/static/images/products/alat-masak.svg", 1, 85000, "QRIS", "Diproses", "22 Okt 2026"),
        ("#ORD-20261018-004", 1, 2, 8, "Meja Belajar Lipat", "/static/images/products/meja-lipat.svg", 1, 75000, "COD", "Selesai", "18 Okt 2026"),
        ("#ORD-20261014-005", 1, 2, 12, "Kipas Angin Mini Portable", "/static/images/products/kipas-mini.svg", 1, 45000, "QRIS", "Selesai", "14 Okt 2026"),
        ("#ORD-20261010-006", 1, 3, 7, "Jaket Himpunan FISIP", "/static/images/products/jaket-fisip.svg", 1, 100000, "QRIS", "Dibatalkan", "10 Okt 2026"),
    ]

    for o in orders_seed:
        cur = conn.execute(
            """
            INSERT INTO orders
            (order_code, buyer_id, seller_id, product_id, product_title, product_image, quantity, total_price, payment_method, status, display_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            o,
        )
        if o[9] == "Dibatalkan":
            conn.execute(
                "INSERT INTO order_cancellations (order_id, reason, cancelled_at) VALUES (?, ?, ?)",
                (cur.lastrowid, "Ingin ganti barang", "10 Okt 2026, 15:40 WIB"),
            )

    # Seed Notifikasi sesuai screenshot notifikasi.png (3 belum dibaca -> badge 3)
    notifs_seed = [
        (1, "Chat", "Pesan dari Sabyan", '"Aku bawa uang pas"', "/chat?conv=1", "/static/images/products/meja-lipat.svg", 0, "5 menit lalu"),
        (1, "Transaksi", "Pesanan Diproses", "Sprei & Bedcover sedang disiapkan penjual.", "/transaksi/2", "/static/images/products/sprei-bedcover.svg", 0, "2 jam lalu"),
        (1, "Transaksi", "Menunggu Pembayaran", "Segera selesaikan pembayaran untuk MacBook Air M1.", "/transaksi/1", "/static/images/products/macbook-air.svg", 0, "Hari ini"),
        (1, "Info", "Akun SSO UI Terverifikasi", "Selamat! Akun mahasiswa UI kamu sudah terverifikasi dan siap bertransaksi aman.", "/profil?tab=akun#panduan-keamanan", "", 1, "2 hari lalu"),
    ]
    conn.executemany(
        """
        INSERT INTO notifications (user_id, category, title, summary, target_url, image_url, is_read, time_label)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        notifs_seed,
    )

    # Seed aktivitas pengguna awal untuk sistem Rekomendasi Untukmu (rule-based scoring)
    activities_seed = [
        (1, "view", 1, "Fashion", 2, None),
        (1, "view", 2, "Dapur & Kebersihan", 5, None),
        (1, "view", 3, "Olahraga & Hobi", 2, None),
        (1, "search", None, "Olahraga & Hobi", None, "raket"),
    ]
    conn.executemany(
        """
        INSERT INTO user_activities (user_id, activity_type, product_id, category, seller_id, keyword)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        activities_seed,
    )
