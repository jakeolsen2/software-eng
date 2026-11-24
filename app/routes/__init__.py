from app.routes.favorites import favorites_bp
from app.routes.pages import pages_bp
from app.routes.pantry import pantry_bp
from app.routes.search import search_bp


def register_blueprints(app):
    app.register_blueprint(pages_bp)
    app.register_blueprint(pantry_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(favorites_bp)
