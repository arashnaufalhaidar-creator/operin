"""Registrasi seluruh Blueprint Flask untuk Operin."""

from routes.auth import auth_bp
from routes.products import products_bp
from routes.cart_wishlist import cart_wishlist_bp
from routes.chat import chat_bp
from routes.transactions import transactions_bp
from routes.notifications import notifications_bp
from routes.profile import profile_bp
from routes.help_faq import help_faq_bp


def register_blueprints(app):
    """Mendaftarkan seluruh blueprint fitur ke aplikasi Flask."""
    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(cart_wishlist_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(transactions_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(help_faq_bp)
