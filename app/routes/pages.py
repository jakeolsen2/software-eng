"""Browser-facing HTML pages: dashboard, search, favorites."""

from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from app.mealdb import (
    MealDBError,
    extract_ingredients,
    get_recipe_details,
    search_by_pantry,
    search_ingredient_names,
)
from app.models import FavoriteRecipe, PantryFullError, PantryItem

pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/")
def dashboard():
    return render_template(
        "dashboard.html",
        pantry_count=len(PantryItem.all()),
        favorite_count=len(FavoriteRecipe.all()),
    )


@pages_bp.route("/ingredients/suggestions")
def ingredient_suggestions():
    query = request.args.get("q", "")
    try:
        matches = search_ingredient_names(query)
    except MealDBError:
        matches = []
    return jsonify(suggestions=matches)


@pages_bp.route("/pantry", methods=["POST"])
def add_pantry_item():
    name = request.form.get("name", "").strip()

    if not name:
        flash("Enter an ingredient name.", "error")
    else:
        try:
            _, created = PantryItem.add(name=name)
        except PantryFullError as exc:
            flash(str(exc), "error")
        else:
            if created:
                flash(f"Added {name}.", "success")
            else:
                flash(f"{name} is already in your list.", "info")

    return redirect(url_for("pages.search_page"))


@pages_bp.route("/pantry/<int:item_id>/delete", methods=["POST"])
def delete_pantry_item(item_id):
    if PantryItem.delete(item_id):
        flash("Ingredient removed.", "success")
    else:
        flash("That ingredient was already removed.", "warning")

    return redirect(url_for("pages.search_page"))


@pages_bp.route("/search")
def search_page():
    ingredient_names = PantryItem.ingredient_names()
    recipes = []

    if ingredient_names:
        try:
            recipes = search_by_pantry(ingredient_names)
        except MealDBError:
            flash("Couldn't reach the recipe service. Try again shortly.", "error")

    favorite_recipe_ids = {favorite.recipe_id for favorite in FavoriteRecipe.all()}
    return render_template(
        "search.html",
        items=PantryItem.all(),
        max_items=PantryItem.MAX_ITEMS,
        recipes=recipes,
        favorite_recipe_ids=favorite_recipe_ids,
    )


@pages_bp.route("/recipes/<recipe_id>")
def recipe_detail(recipe_id):
    try:
        recipe = get_recipe_details(recipe_id)
    except MealDBError:
        flash("Couldn't reach the recipe service. Try again shortly.", "error")
        return redirect(url_for("pages.search_page"))

    if recipe is None:
        flash("That recipe couldn't be found.", "error")
        return redirect(url_for("pages.search_page"))

    is_favorite = FavoriteRecipe.is_favorite(recipe_id)
    ingredients = extract_ingredients(recipe)
    return render_template(
        "recipe_detail.html", recipe=recipe, ingredients=ingredients, is_favorite=is_favorite
    )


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
