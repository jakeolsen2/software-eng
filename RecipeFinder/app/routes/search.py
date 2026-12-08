"""Recipe search driven by whatever's currently in the pantry."""

from flask import flash, render_template

from app.models import FavoriteRecipe, PantryItem
from app.routes import pages_bp
from app.services import MealDBError, search_by_pantry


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
