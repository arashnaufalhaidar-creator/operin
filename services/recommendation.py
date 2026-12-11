"""
Sistem rekomendasi berbasis aturan (Rule-Based Activity Scoring) untuk Operin.

Catatan transparansi sesuai PRD Bagian 3.1.b & Bagian 10:
Rekomendasi ini menggunakan pembobotan aktivitas pengguna (bukan model AI eksternal),
sehingga mudah dipahami, diuji, dan dimodifikasi bobotnya secara manual.
"""

# Bobot skor ketertarikan per jenis aktivitas (mudah diubah secara manual)
ACTIVITY_WEIGHTS = {
    "wishlist": 5,       # Menyimpan barang ke Wishlist -> minat tertinggi
    "cart": 4,           # Memasukkan ke Keranjang
    "view": 3,           # Pernah membuka halaman Detail Produk
    "category": 2,       # Sering memilih / membuka kategori yang sama
    "search_match": 3,   # Kata kunci pencarian cocok dengan judul/deskripsi
    "seller_match": 1,   # Pernah melihat produk dari penjual yang sama
}


def record_activity(db, user_id, activity_type, product_id=None, category=None, seller_id=None, keyword=None):
    """Menyimpan jejak aktivitas pengguna untuk menghitung rekomendasi berikutnya."""
    if not user_id:
        return
    db.execute(
        """
        INSERT INTO user_activities (user_id, activity_type, product_id, category, seller_id, keyword)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (user_id, activity_type, product_id, category, seller_id, keyword),
    )
    db.commit()


def get_recommended_products(db, user_id=None, limit=4):
    """
    Menghitung skor rekomendasi untuk seluruh produk aktif berdasarkan riwayat aktivitas pengguna.
    Mengembalikan daftar produk teratas (default 4 kartu untuk section Rekomendasi Untukmu).
    """
    products = db.execute(
        """
        SELECT p.*, u.full_name AS seller_name, u.rating AS seller_rating
        FROM products p
        JOIN users u ON u.id = p.seller_id
        WHERE p.status = 'Tersedia'
        ORDER BY p.created_at DESC
        """
    ).fetchall()

    if not user_id:
        return products[:limit]

    activities = db.execute(
        """
        SELECT activity_type, product_id, category, seller_id, keyword
        FROM user_activities
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 80
        """,
        (user_id,),
    ).fetchall()

    wishlist_ids = {
        row["product_id"]
        for row in db.execute(
            "SELECT product_id FROM wishlist_items WHERE user_id = ?", (user_id,)
        ).fetchall()
    }

    category_scores = {}
    seller_scores = {}
    viewed_products = set()
    keywords = []

    for act in activities:
        atype = act["activity_type"]
        if act["product_id"]:
            viewed_products.add(act["product_id"])
        if act["category"]:
            category_scores[act["category"]] = category_scores.get(act["category"], 0) + ACTIVITY_WEIGHTS.get(atype, 1)
        if act["seller_id"]:
            seller_scores[act["seller_id"]] = seller_scores.get(act["seller_id"], 0) + ACTIVITY_WEIGHTS["seller_match"]
        if act["keyword"]:
            keywords.append(act["keyword"].lower())

    scored = []
    for idx, prod in enumerate(products):
        score = 0
        if prod["id"] in wishlist_ids:
            score += ACTIVITY_WEIGHTS["wishlist"]
        if prod["id"] in viewed_products:
            score += ACTIVITY_WEIGHTS["view"]
        score += min(category_scores.get(prod["category"], 0), 8)
        score += min(seller_scores.get(prod["seller_id"], 0), 4)

        searchable = f"{prod['title']} {prod['description']} {prod['category']}".lower()
        for kw in keywords:
            if kw and kw in searchable:
                score += ACTIVITY_WEIGHTS["search_match"]

        # Tie-breaker: urutan terbaru (idx kecil = lebih baru)
        scored.append((score, -idx, prod))

    scored.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [item[2] for item in scored[:limit]]


def get_similar_products(db, product, limit=4):
    """
    Rekomendasi Barang Serupa (PRD Bagian 3.19):
    Memprioritaskan kategori sama, lalu kemiripan rentang harga dan lokasi COD.
    """
    candidates = db.execute(
        """
        SELECT p.*, u.full_name AS seller_name, u.rating AS seller_rating
        FROM products p
        JOIN users u ON u.id = p.seller_id
        WHERE p.id != ? AND p.status = 'Tersedia'
        """,
        (product["id"],),
    ).fetchall()

    scored = []
    for cand in candidates:
        score = 0
        if cand["category"] == product["category"]:
            score += 10
        if cand["cod_location"] == product["cod_location"]:
            score += 3
        if cand["condition"] == product["condition"]:
            score += 2
        price_diff = abs(cand["price"] - product["price"])
        if price_diff <= max(product["price"] * 0.4, 50000):
            score += 3
        scored.append((score, -price_diff, cand))

    scored.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [item[2] for item in scored[:limit]]
