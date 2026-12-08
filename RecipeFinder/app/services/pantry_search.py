"""Business rule for turning a pantry's ingredient list into recipes.

Kept separate from any specific provider: this rule (reject an empty
pantry before spending an API call) applies no matter which
RecipeProvider is plugged in underneath.
"""


def search_by_pantry(ingredient_names, provider):
    """Find recipes for a pantry's worth of ingredients.

    Raises ValueError if there are no ingredients to search with, and
    whatever error the provider itself raises if the lookup fails.
    """
    if not ingredient_names:
        raise ValueError("Pantry is empty. Add ingredients before searching.")

    return provider.find_recipes_by_ingredients(ingredient_names)
