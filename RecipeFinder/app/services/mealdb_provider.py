"""Turns TheMealDB's raw HTTP responses into the shapes the rest of the
app needs.

This is where TheMealDB's specific quirks are isolated: its free tier
only filters by one ingredient per request, so multi-ingredient search
has to call it once per ingredient and intersect the results; and a
recipe's ingredients come back as 20 flat strIngredientN/strMeasureN
fields instead of a list.
"""

from app.services.mealdb_client import MealDBClient
from app.services.recipe_provider import RecipeProvider


class MealDBProvider(RecipeProvider):
    """RecipeProvider backed by TheMealDB's free API."""

    def __init__(self, client=None):
        self._client = client or MealDBClient()
        self._ingredient_name_cache = None

    def find_recipes_by_ingredients(self, ingredients):
        """Recipes that use every given ingredient.

        TheMealDB's free tier can't filter by several ingredients in one
        call, so this calls filter.php once per ingredient and keeps only
        the recipe ids that showed up in every single call.
        """
        if not ingredients:
            return []

        results_per_ingredient = []
        for ingredient in ingredients:
            data = self._client.get("filter.php", params={"i": ingredient})
            meals = data.get("meals") or []
            results_per_ingredient.append({meal["idMeal"]: meal for meal in meals})

        common_ids = set(results_per_ingredient[0].keys())
        for meals_by_id in results_per_ingredient[1:]:
            common_ids &= set(meals_by_id.keys())

        return [results_per_ingredient[0][recipe_id] for recipe_id in common_ids]

    def get_recipe_details(self, recipe_id):
        data = self._client.get("lookup.php", params={"i": recipe_id})
        meals = data.get("meals") or []
        return meals[0] if meals else None

    def list_all_ingredients(self):
        """Every ingredient name TheMealDB knows about, cached after the first call."""
        if self._ingredient_name_cache is None:
            data = self._client.get("list.php", params={"i": "list"})
            meals = data.get("meals") or []
            self._ingredient_name_cache = sorted(
                meal["strIngredient"] for meal in meals if meal.get("strIngredient")
            )

        return self._ingredient_name_cache

    def search_ingredient_names(self, query, limit=10):
        query = (query or "").strip().lower()
        if not query:
            return []

        matches = [name for name in self.list_all_ingredients() if query in name.lower()]
        return matches[:limit]
