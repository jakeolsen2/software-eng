from flask import Flask

from app.config import Config
from app.extensions import db
from app.routes import register_blueprints


def create_app(config_class=Config):
    """Application factory. Builds and returns the Flask app."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    register_blueprints(app)

    with app.app_context():
        from app import models

        db.create_all()

    return app
