from app.routes.pages import pages_bp


def register_blueprints(app):
    app.register_blueprint(pages_bp)
