"""
Route Transaksi, Detail Transaksi, Pembatalan Pesanan, Pembayaran (QRIS/COD), dan Penilaian.
Sesuai PRD Bagian 3.9, 3.10, 3.11, dan 3.17.
"""

from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify

import config
from database import get_db
from routes.helpers import get_current_user, login_required, create_notification

transactions_bp = Blueprint("transactions", __name__)


@transactions_bp.route("/transaksi")
@login_required
def transaksi_list():
    """Halaman Daftar Riwayat Transaksi dengan tab status (PRD 3.9 & 3.17)."""
    db = get_db()
    user = get_current_user()
    status_filter = (request.args.get("status") or "Semua").strip()

    all_orders = db.execute(
        """
        SELECT o.*,
               u.full_name AS seller_name,
               r.id AS review_id,
               r.rating AS review_rating
        FROM orders o
        JOIN users u ON u.id = o.seller_id
        LEFT JOIN reviews r ON r.order_id = o.id
        WHERE o.buyer_id = ?
        ORDER BY o.id DESC
        """,
        (user["id"],),
    ).fetchall()

    counts = {
        "Semua": len(all_orders),
        "Menunggu Pembayaran": sum(1 for o in all_orders if o["status"] == "Menunggu Pembayaran"),
        "Diproses": sum(1 for o in all_orders if o["status"] == "Diproses"),
        "Selesai": sum(1 for o in all_orders if o["status"] == "Selesai"),
        "Dibatalkan": sum(1 for o in all_orders if o["status"] == "Dibatalkan"),
    }

    if status_filter != "Semua":
        filtered_orders = [o for o in all_orders if o["status"] == status_filter]
    else:
        filtered_orders = all_orders

    return render_template(
        "transaksi.html",
        orders=filtered_orders,
        counts=counts,
        status_filter=status_filter,
        cancel_reasons=config.CANCEL_REASONS,
    )


@transactions_bp.route("/transaksi/<int:order_id>")
@login_required
def detail_transaksi(order_id):
    """Halaman Detail Transaksi termasuk rincian pembatalan jika dibatalkan (PRD 3.9.d & 3.17.7)."""
    db = get_db()
    user = get_current_user()

    order = db.execute(
        """
        SELECT o.*, u.full_name AS seller_name, u.avatar_color AS seller_color
        FROM orders o
        JOIN users u ON u.id = o.seller_id
        WHERE o.id = ? AND o.buyer_id = ?
        """,
        (order_id, user["id"]),
    ).fetchone()

    if not order:
        flash("Transaksi tidak ditemukan.", "error")
        return redirect(url_for("transactions.transaksi_list"))

    cancellation = db.execute(
        "SELECT * FROM order_cancellations WHERE order_id = ?", (order_id,)
    ).fetchone()

    review = db.execute(
        "SELECT * FROM reviews WHERE order_id = ?", (order_id,)
    ).fetchone()

    return render_template(
        "detail_transaksi.html",
        order=order,
        cancellation=cancellation,
        review=review,
        cancel_reasons=config.CANCEL_REASONS,
    )


@transactions_bp.route("/pembayaran/<int:order_id>", methods=["GET", "POST"])
@login_required
def pembayaran(order_id):
    """Halaman Pembayaran QRIS (Simulasi) & COD (PRD 3.10)."""
    db = get_db()
    user = get_current_user()

    order = db.execute(
        """
        SELECT o.*, u.full_name AS seller_name, p.cod_location
        FROM orders o
        JOIN users u ON u.id = o.seller_id
        LEFT JOIN products p ON p.id = o.product_id
        WHERE o.id = ? AND o.buyer_id = ?
        """,
        (order_id, user["id"]),
    ).fetchone()

    if not order:
        flash("Pesanan tidak ditemukan.", "error")
        return redirect(url_for("transactions.transaksi_list"))

    if request.method == "POST":
        method = (request.form.get("payment_method") or "QRIS").strip()
        if method not in ("QRIS", "COD"):
            method = "QRIS"

        db.execute(
            "UPDATE orders SET payment_method = ?, status = 'Diproses' WHERE id = ?",
            (method, order_id),
        )
        summary = (
            f"{order['product_title']} sedang dipersiapkan penjual (Metode: {method})."
            if method == "QRIS"
            else f"Pesanan {order['product_title']} dengan COD dikonfirmasi. Hubungi penjual untuk sepakati jadwal bertemu."
        )
        create_notification(
            db,
            user["id"],
            "Transaksi",
            "Pesanan Diproses",
            summary,
            url_for("transactions.detail_transaksi", order_id=order_id),
            order["product_image"],
        )
        db.commit()
        flash("Pembayaran dikonfirmasi! Pesananmu kini sedang diproses penjual.", "success")
        return redirect(url_for("transactions.detail_transaksi", order_id=order_id))

    return render_template("pembayaran.html", order=order)


@transactions_bp.route("/transaksi/<int:order_id>/batal", methods=["POST"])
@login_required
def batalkan_pesanan(order_id):
    """Membatalkan pesanan dengan alasan pembatalan (PRD 3.17)."""
    db = get_db()
    user = get_current_user()
    order = db.execute(
        "SELECT * FROM orders WHERE id = ? AND buyer_id = ?",
        (order_id, user["id"]),
    ).fetchone()

    if not order:
        if request.is_json:
            return jsonify({"ok": False, "error": "Pesanan tidak ditemukan."}), 404
        flash("Pesanan tidak ditemukan.", "error")
        return redirect(url_for("transactions.transaksi_list"))

    if order["status"] not in ("Menunggu Pembayaran", "Diproses"):
        msg = "Pesanan dengan status ini tidak dapat dibatalkan."
        if request.is_json:
            return jsonify({"ok": False, "error": msg}), 400
        flash(msg, "error")
        return redirect(url_for("transactions.detail_transaksi", order_id=order_id))

    data = request.get_json(silent=True) or request.form
    reason = (data.get("reason") or "Berubah pikiran").strip()
    cancelled_at = _indonesian_timestamp_now()

    db.execute("UPDATE orders SET status = 'Dibatalkan' WHERE id = ?", (order_id,))
    db.execute(
        """
        INSERT OR REPLACE INTO order_cancellations (order_id, reason, cancelled_at)
        VALUES (?, ?, ?)
        """,
        (order_id, reason, cancelled_at),
    )
    create_notification(
        db,
        user["id"],
        "Transaksi",
        "Pesanan Dibatalkan",
        f"Pesanan {order['product_title']} berhasil dibatalkan ({reason}).",
        url_for("transactions.detail_transaksi", order_id=order_id),
        order["product_image"],
    )
    db.commit()

    if request.is_json:
        return jsonify(
            {
                "ok": True,
                "message": "Pesanan berhasil dibatalkan.",
                "redirect": url_for("transactions.transaksi_list", status="Dibatalkan"),
            }
        )

    flash("Pesanan berhasil dibatalkan.", "success")
    return redirect(url_for("transactions.transaksi_list", status="Dibatalkan"))


@transactions_bp.route("/transaksi/<int:order_id>/selesai", methods=["POST"])
@login_required
def selesaikan_pesanan(order_id):
    """Konfirmasi pesanan diterima oleh pembeli agar status berubah menjadi Selesai."""
    db = get_db()
    user = get_current_user()
    order = db.execute(
        "SELECT * FROM orders WHERE id = ? AND buyer_id = ?",
        (order_id, user["id"]),
    ).fetchone()

    if not order or order["status"] != "Diproses":
        flash("Pesanan tidak dapat ditandai selesai.", "error")
        return redirect(url_for("transactions.transaksi_list"))

    db.execute("UPDATE orders SET status = 'Selesai' WHERE id = ?", (order_id,))
    create_notification(
        db,
        user["id"],
        "Transaksi",
        "Transaksi Selesai",
        f"Terima kasih! Jangan lupa beri penilaian untuk {order['product_title']}.",
        url_for("transactions.penilaian", order_id=order_id),
        order["product_image"],
    )
    db.commit()
    flash("Pesanan ditandai selesai! Yuk beri ulasan untuk penjual.", "success")
    return redirect(url_for("transactions.detail_transaksi", order_id=order_id))


@transactions_bp.route("/penilaian/<int:order_id>", methods=["GET", "POST"])
@login_required
def penilaian(order_id):
    """Halaman Beri Penilaian dan Ulasan setelah transaksi selesai (PRD 3.11)."""
    db = get_db()
    user = get_current_user()

    order = db.execute(
        """
        SELECT o.*, u.full_name AS seller_name, u.avatar_color AS seller_color
        FROM orders o
        JOIN users u ON u.id = o.seller_id
        WHERE o.id = ? AND o.buyer_id = ?
        """,
        (order_id, user["id"]),
    ).fetchone()

    if not order:
        flash("Pesanan tidak ditemukan.", "error")
        return redirect(url_for("transactions.transaksi_list"))

    existing_review = db.execute(
        "SELECT * FROM reviews WHERE order_id = ?", (order_id,)
    ).fetchone()

    if request.method == "POST":
        rating = request.form.get("rating", type=int) or 5
        rating = max(1, min(5, rating))
        comment = (request.form.get("comment") or "").strip()

        if not comment:
            flash("Mohon tuliskan ulasan singkat mengenai barang dan penjual.", "error")
            return redirect(url_for("transactions.penilaian", order_id=order_id))

        if existing_review:
            db.execute(
                "UPDATE reviews SET rating = ?, comment = ? WHERE id = ?",
                (rating, comment, existing_review["id"]),
            )
        else:
            db.execute(
                """
                INSERT INTO reviews (order_id, reviewer_id, seller_id, product_id, rating, comment)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (order_id, user["id"], order["seller_id"], order["product_id"], rating, comment),
            )

        # Hitung ulang rata-rata rating penjual
        avg_row = db.execute(
            "SELECT ROUND(AVG(rating), 1) AS avg_rating FROM reviews WHERE seller_id = ?",
            (order["seller_id"],),
        ).fetchone()
        if avg_row and avg_row["avg_rating"]:
            db.execute(
                "UPDATE users SET rating = ? WHERE id = ?",
                (avg_row["avg_rating"], order["seller_id"]),
            )

        db.commit()
        flash("Terima kasih! Penilaian dan ulasanmu berhasil dikirim.", "success")
        return redirect(url_for("transactions.detail_transaksi", order_id=order_id))

    return render_template("penilaian.html", order=order, existing_review=existing_review)


def _indonesian_timestamp_now():
    months = [
        "Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
        "Jul", "Agu", "Sep", "Okt", "Nov", "Des",
    ]
    now = datetime.now()
    return f"{now.day} {months[now.month - 1]} {now.year}, {now.strftime('%H:%M')} WIB"
