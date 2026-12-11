"""
Route autentikasi: Login (Simulasi SSO UI), Buat Akun, dan Logout.
Sesuai PRD Bagian 3.13 & screenshot login.png.
"""

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash

from database import get_db
from routes.helpers import get_current_user, create_notification

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET"])
def login():
    """Menampilkan halaman Login SSO UI."""
    if get_current_user():
        return redirect(url_for("products.beranda"))

    db = get_db()
    demo_users = db.execute(
        "SELECT id, username, full_name, faculty, email FROM users ORDER BY id ASC LIMIT 5"
    ).fetchall()
    next_url = request.args.get("next", "")
    return render_template("login.html", demo_users=demo_users, next_url=next_url)


@auth_bp.route("/login/sso", methods=["POST"])
def login_sso():
    """
    Simulasi autentikasi SSO UI (belum terhubung server CAS/SSO UI nyata).
    Mendukung login cepat dengan akun demo atau username/email UI yang terdaftar.
    """
    db = get_db()
    identifier = (request.form.get("identifier") or "sarah.mahasiswa").strip().lower()
    next_url = request.form.get("next") or ""

    user = db.execute(
        """
        SELECT * FROM users
        WHERE lower(username) = ? OR lower(email) = ? OR npm = ?
        """,
        (identifier, identifier, identifier),
    ).fetchone()

    if user is None:
        # Jika pengguna mengetik username baru di simulasi SSO, arahkan ke akun demo atau beri info
        flash("Akun SSO UI tidak ditemukan pada data lokal. Gunakan akun demo atau Buat Akun terlebih dahulu.", "error")
        return redirect(url_for("auth.login"))

    session["user_id"] = user["id"]
    flash(f"Selamat datang kembali, {user['full_name']}!", "success")

    if next_url and next_url.startswith("/") and not next_url.startswith("//"):
        return redirect(next_url)
    return redirect(url_for("products.beranda"))


@auth_bp.route("/register", methods=["POST"])
def register():
    """Mendaftarkan akun mahasiswa UI baru ke basis data SQLite."""
    db = get_db()
    full_name = (request.form.get("full_name") or "").strip()
    npm = (request.form.get("npm") or "").strip()
    faculty = (request.form.get("faculty") or "Fakultas Ilmu Komputer 2024").strip()
    email = (request.form.get("email") or "").strip().lower()
    phone = (request.form.get("phone") or "0812-0000-0000").strip()
    password = request.form.get("password") or "operin2026"

    if not full_name or not npm or not email:
        flash("Nama lengkap, NPM, dan Email UI wajib diisi.", "error")
        return redirect(url_for("auth.login"))

    if not (email.endswith("@ui.ac.id") or email.endswith("@cs.ui.ac.id")):
        flash("Gunakan alamat email resmi Universitas Indonesia (@ui.ac.id).", "error")
        return redirect(url_for("auth.login"))

    username = email.split("@")[0]
    existing = db.execute(
        "SELECT id FROM users WHERE lower(email) = ? OR lower(username) = ?",
        (email, username),
    ).fetchone()
    if existing:
        flash("Email atau username UI sudah terdaftar. Silakan masuk melalui SSO.", "error")
        return redirect(url_for("auth.login"))

    cur = db.execute(
        """
        INSERT INTO users (username, full_name, npm, faculty, email, phone, bio, avatar_color, password_hash)
        VALUES (?, ?, ?, ?, ?, ?, ?, '#4A85F6', ?)
        """,
        (
            username,
            full_name,
            npm,
            faculty,
            email,
            phone,
            f"Mahasiswa {faculty} Universitas Indonesia.",
            generate_password_hash(password),
        ),
    )
    new_user_id = cur.lastrowid
    create_notification(
        db,
        new_user_id,
        "Info",
        "Selamat Datang di Operin!",
        "Akun mahasiswa UI kamu berhasil dibuat. Yuk mulai jelajahi atau jual barang bekas berkualitas.",
        "/beranda",
    )
    db.commit()

    session["user_id"] = new_user_id
    flash(f"Akun berhasil dibuat! Selamat datang di Operin, {full_name}.", "success")
    return redirect(url_for("products.beranda"))


@auth_bp.route("/logout", methods=["GET", "POST"])
def logout():
    """Mengakhiri sesi pengguna dan kembali ke halaman Login."""
    session.pop("user_id", None)
    flash("Kamu telah keluar dari akun Operin.", "info")
    return redirect(url_for("auth.login"))
