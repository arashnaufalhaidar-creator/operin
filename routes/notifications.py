"""
Route Notifikasi: Daftar Notifikasi, Filter Kategori, dan Tandai Dibaca (PRD Bagian 3.18).
"""

from flask import Blueprint, render_template, request, redirect, url_for, jsonify

from database import get_db
from routes.helpers import get_current_user, login_required

notifications_bp = Blueprint("notifications", __name__)


@notifications_bp.route("/notifikasi")
@login_required
def notifikasi_list():
    """Halaman Notifikasi dengan tab filter Semua, Chat, Transaksi, Info."""
    db = get_db()
    user = get_current_user()
    category_filter = (request.args.get("kategori") or "Semua").strip()

    all_notifs = db.execute(
        "SELECT * FROM notifications WHERE user_id = ? ORDER BY id DESC",
        (user["id"],),
    ).fetchall()

    counts = {
        "Semua": len(all_notifs),
        "Chat": sum(1 for n in all_notifs if n["category"] == "Chat"),
        "Transaksi": sum(1 for n in all_notifs if n["category"] == "Transaksi"),
        "Info": sum(1 for n in all_notifs if n["category"] == "Info"),
    }

    if category_filter != "Semua":
        notifs = [n for n in all_notifs if n["category"] == category_filter]
    else:
        notifs = all_notifs

    return render_template(
        "notifikasi.html",
        notifications=notifs,
        counts=counts,
        category_filter=category_filter,
    )


@notifications_bp.route("/notifikasi/<int:notif_id>/buka")
@login_required
def open_notification(notif_id):
    """Menandai satu notifikasi sebagai sudah dibaca lalu mengarahkan ke halaman terkait."""
    db = get_db()
    user = get_current_user()
    notif = db.execute(
        "SELECT * FROM notifications WHERE id = ? AND user_id = ?",
        (notif_id, user["id"]),
    ).fetchone()
    if not notif:
        return redirect(url_for("notifications.notifikasi_list"))

    db.execute("UPDATE notifications SET is_read = 1 WHERE id = ?", (notif_id,))
    db.commit()
    return redirect(notif["target_url"] or url_for("notifications.notifikasi_list"))


@notifications_bp.route("/api/notifications/read-all", methods=["POST"])
@login_required
def mark_all_read():
    """Menandai seluruh notifikasi pengguna sebagai sudah dibaca."""
    db = get_db()
    user = get_current_user()
    db.execute("UPDATE notifications SET is_read = 1 WHERE user_id = ?", (user["id"],))
    db.commit()
    if request.is_json:
        return jsonify({"ok": True, "unread_count": 0})
    return redirect(url_for("notifications.notifikasi_list"))
