"""Controller layer package.

Every view function below shares one Blueprint instance (`pages_bp`),
but each module only owns one resource: dashboard, pantry, search,
recipes, or favorites (SRP). Importing those submodules is what
registers their routes on the shared blueprint.
"""

from flask import Blueprint

pages_bp = Blueprint("pages", __name__)

from app.routes import dashboard, favorites, pantry, recipes, search  # noqa: E402,F401


def register_blueprints(app):
    """Register every blueprint the app exposes.

    Adding a new area of the site later means adding one blueprint to
    this tuple, not editing the blueprints already registered here.
    """
    for blueprint in (pages_bp,):
        app.register_blueprint(blueprint)
