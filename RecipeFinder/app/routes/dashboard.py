"""Dashboard page: summary counts of pantry items and favorites."""

from flask import render_template

from app.models import FavoriteRecipe, PantryItem
from app.routes import pages_bp


@pages_bp.route("/")
def dashboard():
    return render_template(
        "dashboard.html",
        pantry_count=len(PantryItem.all()),
        favorite_count=len(FavoriteRecipe.all()),
    )
