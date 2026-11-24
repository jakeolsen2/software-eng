# Talks to MealDB

import requests
from flask import current_app


class MealDBError(Exception):
    pass


_ingredient_name_cache = None


def _get(path, params=None):
    base_url = current_app.config["MEALDB_BASE_URL"]
    api_key = current_app.config["MEALDB_API_KEY"]
    url = f"{base_url}/{api_key}/{path}"

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError) as exc:
        raise MealDBError(f"Failed to reach TheMealDB API: {exc}") from exc


def find_recipes_by_ingredients(ingredients):
    #Searches each ingredient one by one and only keeps whats returned by all searches as mealDB only takes one ingredient at a time.
    if not ingredients:
        return []

    results_per_ingredient = []
    for ingredient in ingredients:
        data = _get("filter.php", params={"i": ingredient})
        meals = data.get("meals") or []
        results_per_ingredient.append({meal["idMeal"]: meal for meal in meals})

    common_ids = set(results_per_ingredient[0].keys())
    for meals_by_id in results_per_ingredient[1:]:
        common_ids &= set(meals_by_id.keys())

    return [results_per_ingredient[0][recipe_id] for recipe_id in common_ids]


def search_by_pantry(ingredient_names):
    """Find recipes for a pantry's worth of ingredients.

    Raises ValueError if there are no ingredients to search with, and
    MealDBError if the API call itself fails.
    """
    if not ingredient_names:
        raise ValueError("Pantry is empty. Add ingredients before searching.")

    return find_recipes_by_ingredients(ingredient_names)


def list_all_ingredients():
    """Every ingredient name TheMealDB knows about, cached after the first call."""
    global _ingredient_name_cache

    if _ingredient_name_cache is None:
        data = _get("list.php", params={"i": "list"})
        meals = data.get("meals") or []
        _ingredient_name_cache = sorted(
            meal["strIngredient"] for meal in meals if meal.get("strIngredient")
        )

    return _ingredient_name_cache


def search_ingredient_names(query, limit=10):
    """Ingredient names containing the query text, case-insensitive."""
    query = (query or "").strip().lower()
    if not query:
        return []

    matches = [name for name in list_all_ingredients() if query in name.lower()]
    return matches[:limit]


def get_recipe_details(recipe_id):
    data = _get("lookup.php", params={"i": recipe_id})
    meals = data.get("meals") or []
    return meals[0] if meals else None


def extract_ingredients(recipe):
    """Pull the (ingredient, measure) pairs out of a MealDB recipe dict.

    MealDB stores up to 20 ingredients as separate strIngredient1..20 /
    strMeasure1..20 fields instead of a list, so this collects the
    non-empty ones into something easy to loop over in a template.
    """
    ingredients = []
    for i in range(1, 21):
        name = (recipe.get(f"strIngredient{i}") or "").strip()
        if not name:
            continue
        measure = (recipe.get(f"strMeasure{i}") or "").strip()
        ingredients.append((name, measure))
    return ingredients
