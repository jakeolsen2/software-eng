"""Favorites: viewing, saving, and removing saved recipes."""

from flask import flash, redirect, render_template, request, url_for

from app.models import FavoriteRecipe
from app.routes import pages_bp


@pages_bp.route("/favorites", methods=["GET"])
def favorites_page():
    return render_template("favorites.html", favorites=FavoriteRecipe.all())


@pages_bp.route("/favorites", methods=["POST"])
def add_favorite():
    recipe_id = request.form.get("recipe_id")
    title = request.form.get("title")
    image_url = request.form.get("image_url")

    if not recipe_id or not title:
        flash("Couldn't save that recipe, missing info.", "error")
    else:
        _, created = FavoriteRecipe.add(
            recipe_id=recipe_id, title=title, image_url=image_url
        )
        if created:
            flash(f"Saved {title} to favorites.", "success")
        else:
            flash(f"{title} is already in your favorites.", "info")

    return redirect(url_for("pages.search_page"))


@pages_bp.route("/favorites/<int:favorite_id>/delete", methods=["POST"])
def delete_favorite(favorite_id):
    if FavoriteRecipe.delete(favorite_id):
        flash("Removed from favorites.", "success")
    else:
        flash("That favorite was already removed.", "warning")

    return redirect(url_for("pages.favorites_page"))
