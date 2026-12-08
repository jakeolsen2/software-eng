"""Abstract interface for a recipe data source.

Routes and other callers are written against this interface, never
against a specific API client. Adding support for a different recipe
API (Spoonacular, Edamam, a local database, ...) means writing one new
subclass here; nothing in app/routes or app/services/__init__.py has to
change to use it. That is the Open/Closed seam in this codebase: the app
is open to new providers, closed to modification of the code that
already depends on this interface.
"""

from abc import ABC, abstractmethod


class RecipeProvider(ABC):
    @abstractmethod
    def find_recipes_by_ingredients(self, ingredients):
        """Return a list of recipe dicts that use every given ingredient."""

    @abstractmethod
    def get_recipe_details(self, recipe_id):
        """Return the full recipe dict for one recipe, or None if unknown."""

    @abstractmethod
    def list_all_ingredients(self):
        """Return every ingredient name the provider knows about."""

    @abstractmethod
    def search_ingredient_names(self, query, limit=10):
        """Return ingredient names containing query, case-insensitive."""
