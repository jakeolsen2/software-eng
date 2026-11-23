from flask import Flask

from app.config import Config
from app.extensions import db


def create_app(config_class=Config):
    """Application factory. Builds and returns the Flask app."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    with app.app_context():
        # Ensures models are registered before creating tables.
        # No models yet, so this currently does nothing.
        db.create_all()

    return app
