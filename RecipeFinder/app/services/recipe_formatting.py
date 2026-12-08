"""Pure data-shaping helpers for recipe dicts. No network calls, no
provider-specific setup, just reformatting data that is already in hand.
"""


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
