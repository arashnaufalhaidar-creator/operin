"""
Entry point utama aplikasi web Operin (Flask + SQLite).

Cara menjalankan secara lokal:
    python3 app.py
Lalu buka http://127.0.0.1:5000 di browser.
"""

import os
from flask import Flask, send_from_directory

import config
from database import init_db, get_db, close_db
from routes import register_blueprints
from routes.helpers import get_current_user, format_rupiah, get_initials


def create_app():
    """Application factory agar mudah diuji dan dimodifikasi."""
    app = Flask(
        __name__,
        static_folder=os.path.join(config.BASE_DIR, "static"),
        template_folder=os.path.join(config.BASE_DIR, "templates"),
    )
    app.config["SECRET_KEY"] = config.SECRET_KEY
    app.config["MAX_CONTENT_LENGTH"] = config.MAX_CONTENT_LENGTH

    # Inisialisasi basis data SQLite & data seed awal
    init_db()
    app.teardown_appcontext(close_db)

    # Daftarkan seluruh blueprint fitur
    register_blueprints(app)

    # Sajikan file unggahan dari UPLOAD_FOLDER (penting saat berjalan di /tmp Vercel)
    @app.route("/uploads/<path:filename>")
    def uploaded_file(filename):
        return send_from_directory(config.UPLOAD_FOLDER, filename)

    # Template filters yang sering dipakai di HTML
    app.jinja_env.filters["rupiah"] = format_rupiah
    app.jinja_env.filters["initials"] = get_initials

    # Context processor: menyuntikkan variabel global ke seluruh template
    @app.context_processor
    def inject_global_context():
        user = get_current_user()
        cart_count = 0
        wishlist_count = 0
        unread_notif_count = 0
        wishlist_product_ids = set()
        recent_notifications = []

        if user:
            db = get_db()
            cart_count = db.execute(
                "SELECT COUNT(*) FROM cart_items WHERE user_id = ?", (user["id"],)
            ).fetchone()[0]
            wishlist_rows = db.execute(
                "SELECT product_id FROM wishlist_items WHERE user_id = ?", (user["id"],)
            ).fetchall()
            wishlist_product_ids = {row["product_id"] for row in wishlist_rows}
            wishlist_count = len(wishlist_product_ids)

            unread_notif_count = db.execute(
                "SELECT COUNT(*) FROM notifications WHERE user_id = ? AND is_read = 0",
                (user["id"],),
            ).fetchone()[0]
            recent_notifications = db.execute(
                "SELECT * FROM notifications WHERE user_id = ? ORDER BY id DESC LIMIT 5",
                (user["id"],),
            ).fetchall()

        return {
            "current_user": user,
            "cart_count": cart_count,
            "wishlist_count": wishlist_count,
            "unread_notif_count": unread_notif_count,
            "wishlist_product_ids": wishlist_product_ids,
            "recent_notifications": recent_notifications,
            "CATEGORIES": config.CATEGORIES,
            "CONDITIONS": config.CONDITIONS,
            "USAGE_DURATIONS": config.USAGE_DURATIONS,
            "COD_LOCATIONS": config.COD_LOCATIONS,
        }

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
