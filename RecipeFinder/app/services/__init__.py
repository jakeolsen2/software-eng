"""Service layer package: talks to a recipe API and shapes its responses
for the rest of the app.

Everything outside this package imports from here, never from
mealdb_client or mealdb_provider directly. That indirection is what
lets the underlying provider be swapped later (see RecipeProvider in
recipe_provider.py) without touching routes or models.
"""

from app.services.exceptions import MealDBError
from app.services.mealdb_provider import MealDBProvider
from app.services.pantry_search import search_by_pantry as _search_by_pantry
from app.services.recipe_formatting import extract_ingredients

# The one recipe provider the app currently talks to.
default_provider = MealDBProvider()


def search_by_pantry(ingredient_names):
    return _search_by_pantry(ingredient_names, default_provider)


def find_recipes_by_ingredients(ingredients):
    return default_provider.find_recipes_by_ingredients(ingredients)


def get_recipe_details(recipe_id):
    return default_provider.get_recipe_details(recipe_id)


def list_all_ingredients():
    return default_provider.list_all_ingredients()


def search_ingredient_names(query, limit=10):
    return default_provider.search_ingredient_names(query, limit=limit)


__all__ = [
    "MealDBError",
    "MealDBProvider",
    "default_provider",
    "search_by_pantry",
    "find_recipes_by_ingredients",
    "get_recipe_details",
    "list_all_ingredients",
    "search_ingredient_names",
    "extract_ingredients",
]
