"""
Route produk: Beranda, Jelajah Barang, Autocomplete API, Detail Produk, dan Jual Barang.
Sesuai PRD Bagian 3.1, 3.2, 3.3, 3.4, dan 3.19.
"""

from flask import Blueprint, render_template, request, redirect, url_for, jsonify, flash

import config
from database import get_db
from routes.helpers import (
    get_current_user,
    login_required,
    save_uploaded_image,
    default_image_for_category,
    create_notification,
)
from services.recommendation import (
    get_recommended_products,
    get_similar_products,
    record_activity,
)

products_bp = Blueprint("products", __name__)


@products_bp.route("/")
def index():
    """Halaman awal: arahkan ke Beranda jika sudah login, atau Login SSO UI sesuai alur PRD 2.2."""
    if get_current_user():
        return redirect(url_for("products.beranda"))
    return redirect(url_for("auth.login"))


@products_bp.route("/beranda")
def beranda():
    """Halaman Beranda (PRD 3.1): Hero, Rekomendasi Untukmu, Kategori Pilihan, Semua Produk."""
    db = get_db()
    user = get_current_user()
    selected_category = (request.args.get("kategori") or "Semua").strip()

    if user and selected_category != "Semua":
        record_activity(db, user["id"], "category", category=selected_category)

    recommended = get_recommended_products(db, user["id"] if user else None, limit=4)

    if selected_category and selected_category != "Semua":
        products = db.execute(
            """
            SELECT p.*, u.full_name AS seller_name, u.rating AS seller_rating
            FROM products p
            JOIN users u ON u.id = p.seller_id
            WHERE p.status = 'Tersedia' AND p.category = ?
            ORDER BY p.created_at DESC
            """,
            (selected_category,),
        ).fetchall()
    else:
        products = db.execute(
            """
            SELECT p.*, u.full_name AS seller_name, u.rating AS seller_rating
            FROM products p
            JOIN users u ON u.id = p.seller_id
            WHERE p.status = 'Tersedia'
            ORDER BY p.created_at DESC
            """
        ).fetchall()

    return render_template(
        "beranda.html",
        recommended_products=recommended,
        products=products,
        selected_category=selected_category,
    )


@products_bp.route("/jelajah")
def jelajah():
    """Halaman Jelajah Barang (PRD 3.2): Pencarian, Filter multi-kriteria, Sorting, Reset, Empty State."""
    db = get_db()
    user = get_current_user()

    q = (request.args.get("q") or "").strip()
    category = (request.args.get("kategori") or "").strip()
    condition = (request.args.get("kondisi") or "").strip()
    usage = (request.args.get("pemakaian") or "").strip()
    location = (request.args.get("lokasi") or "").strip()
    min_price = (request.args.get("harga_min") or "").strip()
    max_price = (request.args.get("harga_max") or "").strip()
    sort_by = (request.args.get("urutkan") or "terbaru").strip()

    if user and q:
        record_activity(db, user["id"], "search", keyword=q, category=category or None)

    sql = """
        SELECT p.*, u.full_name AS seller_name, u.rating AS seller_rating
        FROM products p
        JOIN users u ON u.id = p.seller_id
        WHERE p.status = 'Tersedia'
    """
    params = []

    if q:
        sql += " AND (lower(p.title) LIKE ? OR lower(p.description) LIKE ? OR lower(p.category) LIKE ? OR lower(p.cod_location) LIKE ?)"
        like = f"%{q.lower()}%"
        params.extend([like, like, like, like])

    if category and category != "Semua":
        sql += " AND p.category = ?"
        params.append(category)

    if condition:
        sql += " AND p.condition = ?"
        params.append(condition)

    if usage:
        sql += " AND p.usage_duration = ?"
        params.append(usage)

    if location:
        sql += " AND p.cod_location = ?"
        params.append(location)

    if min_price.isdigit():
        sql += " AND p.price >= ?"
        params.append(int(min_price))

    if max_price.isdigit():
        sql += " AND p.price <= ?"
        params.append(int(max_price))

    if sort_by == "termurah":
        sql += " ORDER BY p.price ASC, p.created_at DESC"
    elif sort_by == "termahal":
        sql += " ORDER BY p.price DESC, p.created_at DESC"
    else:
        sql += " ORDER BY p.created_at DESC, p.id DESC"

    products = db.execute(sql, params).fetchall()

    active_filters = {
        "q": q,
        "kategori": category,
        "kondisi": condition,
        "pemakaian": usage,
        "lokasi": location,
        "harga_min": min_price,
        "harga_max": max_price,
        "urutkan": sort_by,
    }
    has_active_filter = any([category, condition, usage, location, min_price, max_price])

    return render_template(
        "jelajah.html",
        products=products,
        filters=active_filters,
        has_active_filter=has_active_filter,
    )


@products_bp.route("/api/products/suggest")
def suggest_products():
    """Endpoint JSON untuk autocomplete dan rekomendasi pencarian pada halaman Jelajah."""
    q = (request.args.get("q") or "").strip().lower()
    db = get_db()
    if not q:
        rows = db.execute(
            "SELECT id, title, category, price FROM products WHERE status = 'Tersedia' ORDER BY id ASC LIMIT 5"
        ).fetchall()
    else:
        like = f"%{q}%"
        rows = db.execute(
            """
            SELECT id, title, category, price
            FROM products
            WHERE status = 'Tersedia' AND (lower(title) LIKE ? OR lower(category) LIKE ? OR lower(cod_location) LIKE ?)
            ORDER BY CASE WHEN lower(title) LIKE ? THEN 0 ELSE 1 END, id DESC
            LIMIT 6
            """,
            (like, like, like, f"{q}%"),
        ).fetchall()

    return jsonify(
        [
            {"id": r["id"], "title": r["title"], "category": r["category"], "price": r["price"]}
            for r in rows
        ]
    )


@products_bp.route("/produk/<int:product_id>")
def detail_produk(product_id):
    """Halaman Detail Produk (PRD 3.3) beserta Rekomendasi Barang Serupa (PRD 3.19)."""
    db = get_db()
    user = get_current_user()

    product = db.execute(
        """
        SELECT p.*, u.full_name AS seller_name, u.rating AS seller_rating,
               u.is_verified AS seller_verified, u.avatar_color AS seller_color,
               u.faculty AS seller_faculty
        FROM products p
        JOIN users u ON u.id = p.seller_id
        WHERE p.id = ?
        """,
        (product_id,),
    ).fetchone()

    if product is None:
        flash("Produk tidak ditemukan.", "error")
        return redirect(url_for("products.jelajah"))

    photos = db.execute(
        "SELECT * FROM product_photos WHERE product_id = ? ORDER BY sort_order ASC, id ASC",
        (product_id,),
    ).fetchall()

    if user:
        record_activity(
            db,
            user["id"],
            "view",
            product_id=product["id"],
            category=product["category"],
            seller_id=product["seller_id"],
        )

    similar_products = get_similar_products(db, product, limit=4)

    return render_template(
        "detail_produk.html",
        product=product,
        photos=photos,
        similar_products=similar_products,
    )


@products_bp.route("/jual", methods=["GET", "POST"])
@login_required
def jual_barang():
    """Halaman Jual Barang 3 tahap (PRD 3.4): Informasi Barang -> Detail & Harga -> Preview."""
    user = get_current_user()

    if request.method == "POST":
        db = get_db()
        title = (request.form.get("title") or "").strip()
        category = (request.form.get("category") or "").strip()
        condition = (request.form.get("condition") or "Seperti baru").strip()
        usage_duration = (request.form.get("usage_duration") or "< 3 bulan").strip()
        cod_location = (request.form.get("cod_location") or "Fasilkom").strip()
        description = (request.form.get("description") or "").strip()
        raw_price = (request.form.get("price") or "0").replace(".", "").replace(",", "").strip()

        try:
            price = int(raw_price)
        except ValueError:
            price = 0

        if not title or not category or price <= 0 or not description:
            flash("Mohon lengkapi judul, kategori, harga valid, dan deskripsi barang.", "error")
            return redirect(url_for("products.jual_barang"))

        uploaded_urls = []
        for file_item in request.files.getlist("photos")[:5]:
            saved_url = save_uploaded_image(file_item)
            if saved_url:
                uploaded_urls.append(saved_url)

        main_image = uploaded_urls[0] if uploaded_urls else default_image_for_category(category)

        cur = db.execute(
            """
            INSERT INTO products
            (seller_id, title, price, category, condition, usage_duration, cod_location, description, image_url)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user["id"],
                title,
                price,
                category,
                condition,
                usage_duration,
                cod_location,
                description,
                main_image,
            ),
        )
        new_product_id = cur.lastrowid

        photo_list = uploaded_urls if uploaded_urls else [main_image]
        for idx, url in enumerate(photo_list):
            db.execute(
                "INSERT INTO product_photos (product_id, image_url, sort_order) VALUES (?, ?, ?)",
                (new_product_id, url, idx),
            )

        create_notification(
            db,
            user["id"],
            "Info",
            "Barang Berhasil Dipublikasikan",
            f'"{title}" kini tampil di Operin dan siap dilihat mahasiswa UI lainnya.',
            url_for("products.detail_produk", product_id=new_product_id),
            main_image,
        )
        db.commit()

        flash(f'Barang "{title}" berhasil dipublikasikan!', "success")
        return redirect(url_for("products.detail_produk", product_id=new_product_id))

    return render_template("jual.html")
