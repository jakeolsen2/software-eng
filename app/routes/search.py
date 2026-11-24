from flask import Blueprint, jsonify

from app.mealdb import MealDBError, search_by_pantry
from app.models import PantryItem

search_bp = Blueprint("search", __name__, url_prefix="/search")


@search_bp.route("", methods=["GET"])
def search_recipes():
    ingredient_names = PantryItem.ingredient_names()

    try:
        recipes = search_by_pantry(ingredient_names)
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    except MealDBError as exc:
        return jsonify(error=str(exc)), 502

    return jsonify(recipes=recipes)
