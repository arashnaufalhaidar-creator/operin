"""
Fungsi utilitas bersama untuk seluruh route/blueprint Operin.
"""

import os
import uuid
from functools import wraps
from flask import session, redirect, url_for, request, jsonify, flash

import config
from database import get_db


def get_current_user():
    """Mengambil data pengguna yang sedang login dari sesi, atau None jika belum login."""
    user_id = session.get("user_id")
    if not user_id:
        return None
    db = get_db()
    user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if user is None:
        session.pop("user_id", None)
    return user


def login_required(view):
    """Decorator untuk melindungi halaman/API yang membutuhkan akun login."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        user = get_current_user()
        if user is None:
            if request.path.startswith("/api/"):
                return jsonify({"ok": False, "error": "Silakan login terlebih dahulu.", "redirect": url_for("auth.login")}), 401
            flash("Silakan masuk dengan akun SSO UI terlebih dahulu.", "info")
            return redirect(url_for("auth.login", next=request.full_path))
        return view(*args, **kwargs)
    return wrapped


def format_rupiah(amount):
    """Memformat angka integer menjadi format mata uang Rupiah, contoh: Rp90.000."""
    try:
        value = int(amount or 0)
    except (TypeError, ValueError):
        value = 0
    return f"Rp{value:,}".replace(",", ".")


def get_initials(full_name):
    """Mengambil huruf inisial pertama dari nama lengkap untuk avatar bulat."""
    if not full_name:
        return "U"
    return full_name.strip()[0].upper()


def allowed_image_file(filename):
    """Memvalidasi ekstensi file gambar unggahan."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in config.ALLOWED_IMAGE_EXTENSIONS


def save_uploaded_image(file_storage):
    """Menyimpan gambar unggahan ke folder upload aktif dan mengembalikan URL relatifnya."""
    if not file_storage or not file_storage.filename:
        return None
    if not allowed_image_file(file_storage.filename):
        return None
    os.makedirs(config.UPLOAD_FOLDER, exist_ok=True)
    ext = file_storage.filename.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex[:12]}.{ext}"
    save_path = os.path.join(config.UPLOAD_FOLDER, unique_name)
    file_storage.save(save_path)
    if config.USE_TMP_STORAGE:
        return f"/uploads/{unique_name}"
    return f"/static/uploads/{unique_name}"


def create_notification(db, user_id, category, title, summary, target_url="/notifikasi", image_url=""):
    """Menambahkan notifikasi baru ke tabel notifications."""
    db.execute(
        """
        INSERT INTO notifications (user_id, category, title, summary, target_url, image_url, is_read, time_label)
        VALUES (?, ?, ?, ?, ?, ?, 0, 'Baru saja')
        """,
        (user_id, category, title, summary, target_url, image_url),
    )


def default_image_for_category(category):
    """Gambar SVG default berdasarkan kategori jika penjual tidak mengunggah foto."""
    mapping = {
        "Perabot": "/static/images/products/meja-lipat.svg",
        "Elektronik": "/static/images/products/macbook-air.svg",
        "Dapur & Kebersihan": "/static/images/products/alat-masak.svg",
        "Fashion": "/static/images/products/tas-ransel.svg",
        "Kecantikan": "/static/images/products/skincare-set.svg",
        "Buku & Alat Kuliah": "/static/images/products/buku-kalkulus.svg",
        "Olahraga & Hobi": "/static/images/products/raket-badminton.svg",
    }
    return mapping.get(category, "/static/images/products/tas-ransel.svg")
