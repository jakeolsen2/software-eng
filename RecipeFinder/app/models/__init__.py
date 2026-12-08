"""Model layer package.

Each model lives in its own module (SRP: one class, one file, one
reason to change), but callers keep doing `from app.models import
PantryItem` exactly as before, since this re-exports both models and
the shared exception.
"""

from app.models.exceptions import PantryFullError
from app.models.favorite_recipe import FavoriteRecipe
from app.models.pantry_item import PantryItem

__all__ = ["PantryItem", "FavoriteRecipe", "PantryFullError"]
