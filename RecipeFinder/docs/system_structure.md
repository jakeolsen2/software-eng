# Recipe Finder — System Structure and Critical Algorithm

This describes the structure of the system as actually implemented, and the one algorithm
in it that isn't simple CRUD.

## 1. Overview

Recipe Finder is a Flask web application. A user keeps a short list of ingredients they
have on hand (max 5), and the app searches TheMealDB's API for recipes that use all of
them. Matching recipes can be saved as favorites, which cache the recipe's id, title, and
image so they render again without another API call.

## 2. Module Layout and Responsibilities

```
app/
├── __init__.py       create_app(): application factory, registers blueprints,
│                      initializes the database
├── config.py          Config: settings loaded from environment variables (secret key,
│                      database URI, MealDB base URL and API key)
├── extensions.py       the shared Flask-SQLAlchemy `db` instance
├── models/              one module per model, so each class has one reason to change:
│   ├── pantry_item.py      PantryItem — pantry persistence and the 5-item cap
│   ├── favorite_recipe.py  FavoriteRecipe — favorites persistence
│   └── exceptions.py       PantryFullError
├── services/            the recipe-API layer, also split by responsibility:
│   ├── recipe_provider.py   RecipeProvider — the abstract interface routes depend on
│   ├── mealdb_client.py     MealDBClient — the only code that calls `requests` against
│   │                      TheMealDB, turning transport failures into MealDBError
│   ├── mealdb_provider.py   MealDBProvider(RecipeProvider) — TheMealDB-specific logic:
│   │                      the ingredient call-and-intersect search, ingredient caching
│   ├── pantry_search.py     search_by_pantry() — the "reject an empty pantry" rule,
│   │                      written against RecipeProvider, not against MealDB specifically
│   ├── recipe_formatting.py extract_ingredients() — reshapes a raw recipe dict for templates
│   └── __init__.py          the only module anything outside app/services imports from
├── routes/              one module per resource, all sharing a single blueprint:
│   ├── dashboard.py        GET /
│   ├── pantry.py            pantry add/delete + ingredient autocomplete
│   ├── search.py            GET /search
│   ├── recipes.py           GET /recipes/<id>
│   └── favorites.py         favorites list/add/delete
├── templates/           Jinja templates: base.html (shared nav + flash region) and one
│                      template per page, each extending it
└── static/             shared stylesheet and the ingredient-autocomplete JS
```

Each layer has one job:

- **Models** (`models/`) own persistence and the rules around it: `PantryItem.add()`
  enforces the 5-item cap (raising `PantryFullError` rather than silently failing or
  letting the database do it) and treats re-adding an existing ingredient as a no-op
  rather than a duplicate row; `FavoriteRecipe.add()` does the same for re-favoriting a
  recipe already saved. Both expose `to_dict()` for reuse outside a template (tests, or a
  future API). Each model lives in its own file, so a change to one never risks touching
  the other.
- **Services** (`services/`) own everything about talking to a recipe API. `mealdb_client.py`
  is the only code that calls `requests` directly, and it's the only place that needs to
  know what a `requests` exception, an HTTP error status, or malformed JSON look like —
  they all become the one `MealDBError` type. `mealdb_provider.py` builds on the client to
  implement `RecipeProvider`, the interface everything else in the app is written against.
  Swapping TheMealDB for a different recipe API later means writing one new
  `RecipeProvider` subclass; nothing in `app/routes` or the rest of `app/services` would
  need to change, since they only ever import from `services/__init__.py`.
- **Routes** (`routes/`) stay thin: parse the request, call a model or service function,
  flash a message, redirect or render. The only real branching in a route is deciding
  which flash message/status applies to which outcome (success, not-found, duplicate,
  capacity reached, API failure) — the outcomes themselves are computed elsewhere. Each
  route module owns one resource (dashboard, pantry, search, recipes, favorites), all
  registered on the same Flask blueprint so URLs stay unchanged.
- **Templates** render what the routes hand them and share one layout (`base.html`) so
  every page has the same nav bar and the same flash-message region.

## 3. Critical Algorithm: Multi-Ingredient Search Over a Single-Ingredient API

TheMealDB's free API tier only supports filtering recipes by **one ingredient per
request** (`filter.php?i=<ingredient>`); filtering by several ingredients in one call is a
paid-tier-only feature. Since the entire point of this app is "what can I make from
several ingredients at once," `MealDBProvider.find_recipes_by_ingredients()` in
`services/mealdb_provider.py` works around this with a call-and-intersect approach:

1. For each ingredient in the pantry, call `filter.php?i=<ingredient>` separately. Each
   call returns the set of recipes that use that one ingredient, indexed by recipe id
   (`{idMeal: meal_dict}`).
2. Take the set of recipe ids returned for the first ingredient, then intersect it with
   the set of recipe ids returned for every other ingredient, using Python's `set &=`.
   What's left after intersecting across every ingredient is exactly the recipes that use
   **all** of them, not just some.
3. Map those surviving ids back to their full recipe data (image, title) from the first
   ingredient's result set, and return that list.

```python
results_per_ingredient = []
for ingredient in ingredients:
    data = self._client.get("filter.php", params={"i": ingredient})
    meals = data.get("meals") or []
    results_per_ingredient.append({meal["idMeal"]: meal for meal in meals})

common_ids = set(results_per_ingredient[0].keys())
for meals_by_id in results_per_ingredient[1:]:
    common_ids &= set(meals_by_id.keys())

return [results_per_ingredient[0][recipe_id] for recipe_id in common_ids]
```

Consequences this drives elsewhere in the system:

- **Cost scales with ingredient count.** N ingredients means N API calls per search. This
  is the direct reason the pantry is capped at 5 items (`PantryItem.MAX_ITEMS`) — it bounds
  the worst case to 5 sequential calls to TheMealDB per search, not an unbounded number.
- **Empty input is handled before any network call.** `search_by_pantry()`
  (`services/pantry_search.py`) raises a plain `ValueError` immediately if the ingredient
  list is empty, so an empty pantry never reaches `find_recipes_by_ingredients()` and
  never spends an API call for nothing. This rule is written against the `RecipeProvider`
  interface, not against `MealDBProvider` specifically, so it still applies if the
  provider is ever swapped.
- **A failure on any single call aborts the whole search.** Each `filter.php` call goes
  through the shared `MealDBClient.get()` helper, so a network error or bad response on,
  say, the 3rd of 5 ingredients raises `MealDBError` immediately rather than returning
  partial or misleading results from only some of the ingredients.
- **Recipe matching is "uses all of them," not "uses any of them."** This is a deliberate
  intersection, not a union — a search is meant to answer "what can I actually cook right
  now," which means every selected ingredient should be usable in the result, not just one
  of several.

## 4. Error Handling Strategy

Every outward-facing failure mode in the system collapses to one of two exception types,
each owned by the layer that understands it:

- `MealDBError` (`services/exceptions.py`, raised from `services/mealdb_client.py`) —
  anything that goes wrong talking to TheMealDB: connection failure, non-2xx response, or
  a response body that isn't valid JSON.
- `PantryFullError` (`models/exceptions.py`) — attempting to add a 6th ingredient.

Routes only ever need to catch these two types (plus the plain `ValueError` for an empty
search), never a raw `requests` exception or a raw SQLAlchemy integrity error. Each is
translated into a specific flash message and a redirect back to the page the user was on,
so every failure mode is visible to the user rather than surfacing as a 500 error.
