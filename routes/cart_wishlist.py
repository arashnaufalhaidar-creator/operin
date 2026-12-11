"""
Route Keranjang Belanja dan Wishlist (PRD Bagian 3.5 & 3.6).
"""

import uuid
from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, jsonify, flash

from database import get_db
from routes.helpers import get_current_user, login_required, create_notification
from services.recommendation import record_activity

cart_wishlist_bp = Blueprint("cart_wishlist", __name__)


@cart_wishlist_bp.route("/keranjang")
@login_required
def keranjang():
    """Halaman Keranjang Belanja (PRD 3.5)."""
    db = get_db()
    user = get_current_user()

    items = db.execute(
        """
        SELECT c.id AS cart_id, c.quantity, p.*, u.full_name AS seller_name
        FROM cart_items c
        JOIN products p ON p.id = c.product_id
        JOIN users u ON u.id = p.seller_id
        WHERE c.user_id = ?
        ORDER BY c.created_at DESC
        """,
        (user["id"],),
    ).fetchall()

    subtotal = sum(item["price"] * item["quantity"] for item in items)
    return render_template("keranjang.html", items=items, subtotal=subtotal)


@cart_wishlist_bp.route("/api/cart/add", methods=["POST"])
@login_required
def add_to_cart():
    """Menambahkan produk ke keranjang via AJAX."""
    db = get_db()
    user = get_current_user()
    data = request.get_json(silent=True) or request.form
    product_id = data.get("product_id")

    product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if not product:
        return jsonify({"ok": False, "error": "Produk tidak ditemukan."}), 404

    if product["seller_id"] == user["id"]:
        return jsonify({"ok": False, "error": "Kamu tidak bisa membeli barang milikmu sendiri."}), 400

    existing = db.execute(
        "SELECT id FROM cart_items WHERE user_id = ? AND product_id = ?",
        (user["id"], product["id"]),
    ).fetchone()

    if not existing:
        db.execute(
            "INSERT INTO cart_items (user_id, product_id, quantity) VALUES (?, ?, 1)",
            (user["id"], product["id"]),
        )
        record_activity(
            db,
            user["id"],
            "cart",
            product_id=product["id"],
            category=product["category"],
            seller_id=product["seller_id"],
        )
        message = f'"{product["title"]}" ditambahkan ke Keranjang.'
    else:
        message = f'"{product["title"]}" sudah ada di Keranjang.'

    db.commit()
    count = db.execute("SELECT COUNT(*) FROM cart_items WHERE user_id = ?", (user["id"],)).fetchone()[0]
    return jsonify({"ok": True, "count": count, "message": message})


@cart_wishlist_bp.route("/keranjang/hapus/<int:product_id>", methods=["POST"])
@login_required
def remove_from_cart(product_id):
    """Menghapus produk dari keranjang."""
    db = get_db()
    user = get_current_user()
    db.execute(
        "DELETE FROM cart_items WHERE user_id = ? AND product_id = ?",
        (user["id"], product_id),
    )
    db.commit()

    if request.is_json:
        count = db.execute("SELECT COUNT(*) FROM cart_items WHERE user_id = ?", (user["id"],)).fetchone()[0]
        return jsonify({"ok": True, "count": count})

    flash("Barang dihapus dari Keranjang.", "info")
    return redirect(url_for("cart_wishlist.keranjang"))


@cart_wishlist_bp.route("/keranjang/checkout", methods=["POST"])
@login_required
def checkout_cart():
    """Membuat transaksi dari barang yang dipilih di keranjang lalu mengarahkan ke Pembayaran."""
    db = get_db()
    user = get_current_user()

    selected_ids = request.form.getlist("selected_products")
    if selected_ids:
        placeholders = ",".join("?" for _ in selected_ids)
        items = db.execute(
            f"""
            SELECT c.product_id, c.quantity, p.*
            FROM cart_items c
            JOIN products p ON p.id = c.product_id
            WHERE c.user_id = ? AND c.product_id IN ({placeholders})
            """,
            [user["id"], *selected_ids],
        ).fetchall()
    else:
        items = db.execute(
            """
            SELECT c.product_id, c.quantity, p.*
            FROM cart_items c
            JOIN products p ON p.id = c.product_id
            WHERE c.user_id = ?
            """,
            (user["id"],),
        ).fetchall()

    if not items:
        flash("Pilih minimal satu barang di keranjang untuk Checkout.", "error")
        return redirect(url_for("cart_wishlist.keranjang"))

    first_order_id = None
    today_label = _indonesian_date_today()

    for item in items:
        order_code = f"#ORD-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:4].upper()}"
        cur = db.execute(
            """
            INSERT INTO orders
            (order_code, buyer_id, seller_id, product_id, product_title, product_image, quantity, total_price, payment_method, status, display_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'QRIS', 'Menunggu Pembayaran', ?)
            """,
            (
                order_code,
                user["id"],
                item["seller_id"],
                item["id"],
                item["title"],
                item["image_url"],
                item["quantity"],
                item["price"] * item["quantity"],
                today_label,
            ),
        )
        oid = cur.lastrowid
        if first_order_id is None:
            first_order_id = oid

        create_notification(
            db,
            user["id"],
            "Transaksi",
            "Menunggu Pembayaran",
            f"Segera selesaikan pembayaran untuk {item['title']}.",
            url_for("transactions.detail_transaksi", order_id=oid),
            item["image_url"],
        )
        db.execute(
            "DELETE FROM cart_items WHERE user_id = ? AND product_id = ?",
            (user["id"], item["id"]),
        )

    db.commit()
    flash("Pesanan berhasil dibuat! Silakan pilih metode pembayaran.", "success")
    return redirect(url_for("transactions.pembayaran", order_id=first_order_id))


@cart_wishlist_bp.route("/beli-sekarang/<int:product_id>", methods=["POST"])
@login_required
def beli_sekarang(product_id):
    """Alur Beli Sekarang dari Detail Produk langsung ke Pembayaran (PRD 3.3.10)."""
    db = get_db()
    user = get_current_user()
    product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if not product:
        flash("Produk tidak ditemukan.", "error")
        return redirect(url_for("products.jelajah"))

    if product["seller_id"] == user["id"]:
        flash("Kamu tidak bisa membeli barang milikmu sendiri.", "error")
        return redirect(url_for("products.detail_produk", product_id=product_id))

    order_code = f"#ORD-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:4].upper()}"
    today_label = _indonesian_date_today()

    cur = db.execute(
        """
        INSERT INTO orders
        (order_code, buyer_id, seller_id, product_id, product_title, product_image, quantity, total_price, payment_method, status, display_date)
        VALUES (?, ?, ?, ?, ?, ?, 1, ?, 'QRIS', 'Menunggu Pembayaran', ?)
        """,
        (
            order_code,
            user["id"],
            product["seller_id"],
            product["id"],
            product["title"],
            product["image_url"],
            product["price"],
            today_label,
        ),
    )
    order_id = cur.lastrowid

    create_notification(
        db,
        user["id"],
        "Transaksi",
        "Menunggu Pembayaran",
        f"Segera selesaikan pembayaran untuk {product['title']}.",
        url_for("transactions.detail_transaksi", order_id=order_id),
        product["image_url"],
    )
    db.commit()
    return redirect(url_for("transactions.pembayaran", order_id=order_id))


@cart_wishlist_bp.route("/wishlist")
@login_required
def wishlist():
    """Halaman Wishlist Saya (PRD 3.6)."""
    db = get_db()
    user = get_current_user()
    items = db.execute(
        """
        SELECT w.id AS wishlist_id, p.*, u.full_name AS seller_name, u.rating AS seller_rating
        FROM wishlist_items w
        JOIN products p ON p.id = w.product_id
        JOIN users u ON u.id = p.seller_id
        WHERE w.user_id = ?
        ORDER BY w.created_at DESC
        """,
        (user["id"],),
    ).fetchall()
    return render_template("wishlist.html", items=items)


@cart_wishlist_bp.route("/api/wishlist/toggle", methods=["POST"])
@login_required
def toggle_wishlist():
    """Menambah atau menghapus produk dari Wishlist via AJAX."""
    db = get_db()
    user = get_current_user()
    data = request.get_json(silent=True) or request.form
    product_id = data.get("product_id")

    product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if not product:
        return jsonify({"ok": False, "error": "Produk tidak ditemukan."}), 404

    existing = db.execute(
        "SELECT id FROM wishlist_items WHERE user_id = ? AND product_id = ?",
        (user["id"], product["id"]),
    ).fetchone()

    if existing:
        db.execute("DELETE FROM wishlist_items WHERE id = ?", (existing["id"],))
        in_wishlist = False
        message = f'"{product["title"]}" dihapus dari Wishlist.'
    else:
        db.execute(
            "INSERT INTO wishlist_items (user_id, product_id) VALUES (?, ?)",
            (user["id"], product["id"]),
        )
        record_activity(
            db,
            user["id"],
            "wishlist",
            product_id=product["id"],
            category=product["category"],
            seller_id=product["seller_id"],
        )
        in_wishlist = True
        message = f'"{product["title"]}" disimpan ke Wishlist.'

    db.commit()
    count = db.execute("SELECT COUNT(*) FROM wishlist_items WHERE user_id = ?", (user["id"],)).fetchone()[0]
    return jsonify({"ok": True, "in_wishlist": in_wishlist, "count": count, "message": message})


def _indonesian_date_today():
    months = [
        "Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
        "Jul", "Agu", "Sep", "Okt", "Nov", "Des",
    ]
    now = datetime.now()
    return f"{now.day} {months[now.month - 1]} {now.year}"
