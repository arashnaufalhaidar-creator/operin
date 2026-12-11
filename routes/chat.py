"""
Route Chat antara Pembeli dan Penjual (PRD Bagian 3.7).
"""

from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, jsonify, flash

from database import get_db
from routes.helpers import get_current_user, login_required, create_notification

chat_bp = Blueprint("chat", __name__)


@chat_bp.route("/chat")
@login_required
def chat_index():
    """Halaman Chat dengan daftar percakapan, pencarian, filter Beli/Jual, dan ruang percakapan."""
    db = get_db()
    user = get_current_user()

    selected_conv_id = request.args.get("conv", type=int)

    raw_convs = db.execute(
        """
        SELECT c.*,
               buyer.full_name AS buyer_name, buyer.avatar_color AS buyer_color,
               seller.full_name AS seller_name, seller.avatar_color AS seller_color,
               p.title AS product_title, p.price AS product_price, p.condition AS product_condition,
               p.image_url AS product_image
        FROM conversations c
        JOIN users buyer ON buyer.id = c.buyer_id
        JOIN users seller ON seller.id = c.seller_id
        LEFT JOIN products p ON p.id = c.product_id
        WHERE c.buyer_id = ? OR c.seller_id = ?
        ORDER BY c.updated_at DESC, c.id DESC
        """,
        (user["id"], user["id"]),
    ).fetchall()

    conversations = []
    for c in raw_convs:
        last_msg = db.execute(
            "SELECT * FROM messages WHERE conversation_id = ? ORDER BY id DESC LIMIT 1",
            (c["id"],),
        ).fetchone()
        is_buyer = c["buyer_id"] == user["id"]
        partner_id = c["seller_id"] if is_buyer else c["buyer_id"]
        partner_name = c["seller_name"] if is_buyer else c["buyer_name"]
        partner_color = c["seller_color"] if is_buyer else c["buyer_color"]

        snippet = "Mulai percakapan..."
        last_time = ""
        if last_msg:
            prefix = "Kamu: " if last_msg["sender_id"] == user["id"] else ""
            snippet = f"{prefix}{last_msg['body']}"
            last_time = last_msg["sent_time"]

        conversations.append(
            {
                "id": c["id"],
                "role": "beli" if is_buyer else "jual",
                "partner_id": partner_id,
                "partner_name": partner_name,
                "partner_color": partner_color,
                "product_id": c["product_id"],
                "product_title": c["product_title"] or "Produk Operin",
                "product_price": c["product_price"] or 0,
                "product_condition": c["product_condition"] or "Bekas, layak pakai",
                "product_image": c["product_image"] or "",
                "last_snippet": snippet,
                "last_time": last_time,
            }
        )

    active_conv = None
    active_messages = []
    if conversations:
        if selected_conv_id:
            active_conv = next((c for c in conversations if c["id"] == selected_conv_id), conversations[0])
        else:
            active_conv = conversations[0]

        active_messages = db.execute(
            "SELECT * FROM messages WHERE conversation_id = ? ORDER BY id ASC",
            (active_conv["id"],),
        ).fetchall()

    return render_template(
        "chat.html",
        conversations=conversations,
        active_conv=active_conv,
        active_messages=active_messages,
        mobile_open_room=bool(selected_conv_id),
    )


@chat_bp.route("/chat/start/<int:product_id>")
@login_required
def start_chat_product(product_id):
    """Membuka atau membuat ruang percakapan terkait produk tertentu."""
    db = get_db()
    user = get_current_user()
    product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if not product:
        flash("Produk tidak ditemukan.", "error")
        return redirect(url_for("chat.chat_index"))

    if product["seller_id"] == user["id"]:
        flash("Ini adalah produk milikmu sendiri.", "info")
        return redirect(url_for("chat.chat_index"))

    existing = db.execute(
        """
        SELECT id FROM conversations
        WHERE buyer_id = ? AND seller_id = ? AND product_id = ?
        """,
        (user["id"], product["seller_id"], product["id"]),
    ).fetchone()

    if existing:
        return redirect(url_for("chat.chat_index", conv=existing["id"]))

    cur = db.execute(
        "INSERT INTO conversations (buyer_id, seller_id, product_id) VALUES (?, ?, ?)",
        (user["id"], product["seller_id"], product["id"]),
    )
    conv_id = cur.lastrowid
    now_hm = datetime.now().strftime("%H.%M")
    db.execute(
        "INSERT INTO messages (conversation_id, sender_id, body, sent_time) VALUES (?, ?, ?, ?)",
        (conv_id, user["id"], f"Halo kak, apakah {product['title']} masih tersedia?", now_hm),
    )
    db.commit()
    return redirect(url_for("chat.chat_index", conv=conv_id))


@chat_bp.route("/chat/seller/<int:seller_id>")
@login_required
def start_chat_seller(seller_id):
    """Membuka atau membuat ruang percakapan langsung dengan seorang penjual."""
    db = get_db()
    user = get_current_user()
    if seller_id == user["id"]:
        return redirect(url_for("chat.chat_index"))

    existing = db.execute(
        """
        SELECT id FROM conversations
        WHERE (buyer_id = ? AND seller_id = ?) OR (buyer_id = ? AND seller_id = ?)
        ORDER BY updated_at DESC LIMIT 1
        """,
        (user["id"], seller_id, seller_id, user["id"]),
    ).fetchone()

    if existing:
        return redirect(url_for("chat.chat_index", conv=existing["id"]))

    seller_product = db.execute(
        "SELECT id FROM products WHERE seller_id = ? ORDER BY id DESC LIMIT 1",
        (seller_id,),
    ).fetchone()
    cur = db.execute(
        "INSERT INTO conversations (buyer_id, seller_id, product_id) VALUES (?, ?, ?)",
        (user["id"], seller_id, seller_product["id"] if seller_product else None),
    )
    db.commit()
    return redirect(url_for("chat.chat_index", conv=cur.lastrowid))


@chat_bp.route("/api/chat/<int:conv_id>/messages", methods=["POST"])
@login_required
def send_message(conv_id):
    """Mengirim pesan baru pada percakapan dan menyimpannya ke SQLite."""
    db = get_db()
    user = get_current_user()
    conv = db.execute(
        "SELECT * FROM conversations WHERE id = ? AND (buyer_id = ? OR seller_id = ?)",
        (conv_id, user["id"], user["id"]),
    ).fetchone()
    if not conv:
        return jsonify({"ok": False, "error": "Percakapan tidak ditemukan."}), 404

    data = request.get_json(silent=True) or request.form
    body = (data.get("body") or "").strip()
    if not body:
        return jsonify({"ok": False, "error": "Pesan tidak boleh kosong."}), 400

    sent_time = datetime.now().strftime("%H.%M")
    cur = db.execute(
        "INSERT INTO messages (conversation_id, sender_id, body, sent_time) VALUES (?, ?, ?, ?)",
        (conv_id, user["id"], body, sent_time),
    )
    db.execute(
        "UPDATE conversations SET updated_at = CURRENT_TIMESTAMP WHERE id = ?",
        (conv_id,),
    )

    partner_id = conv["seller_id"] if conv["buyer_id"] == user["id"] else conv["buyer_id"]
    create_notification(
        db,
        partner_id,
        "Chat",
        f"Pesan dari {user['full_name']}",
        f'"{body[:80]}"',
        url_for("chat.chat_index", conv=conv_id),
    )
    db.commit()

    return jsonify(
        {
            "ok": True,
            "message": {
                "id": cur.lastrowid,
                "body": body,
                "sent_time": sent_time,
                "is_mine": True,
            },
        }
    )
