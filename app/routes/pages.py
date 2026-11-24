"""Browser-facing HTML pages: dashboard, pantry, search, favorites."""

from flask import Blueprint, render_template

pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/")
def dashboard():
    return render_template("dashboard.html")


@pages_bp.route("/pantry")
def pantry_page():
    return render_template("pantry.html")


@pages_bp.route("/search")
def search_page():
    return render_template("search.html")


@pages_bp.route("/favorites")
def favorites_page():
    return render_template("favorites.html")
