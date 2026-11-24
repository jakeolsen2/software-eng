# Talks to MealDB

import requests
from flask import current_app


class MealDBError(Exception):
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


    def get_recipe_details(recipe_id):
        data = _get("lookup.php", params={"i": recipe_id})
        meals = data.get("meals") or []
        return meals[0] if meals else None
