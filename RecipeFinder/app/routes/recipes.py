"""Single-recipe detail page."""

from flask import flash, redirect, render_template, url_for

from app.models import FavoriteRecipe
from app.routes import pages_bp
from app.services import MealDBError, extract_ingredients, get_recipe_details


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
