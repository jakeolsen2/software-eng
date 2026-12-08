# System Statechart Diagrams — Recipe Finder

Recipe Finder is mostly CRUD, so there is no single large state machine the way a
desktop app with modes would have. These three statecharts cover every place in the
app where behavior genuinely depends on a prior state transition, traced to the actual
code driving each one.

## 1. Favorite Status (`FavoriteRecipe`)

Tracks whether a given `recipe_id` is currently saved.

```mermaid
stateDiagram-v2
    [*] --> NotFavorited

    NotFavorited --> Favorited: POST /favorites (FavoriteRecipe.add, created=True)
    Favorited --> NotFavorited: POST /favorites/&lt;id&gt;/delete (FavoriteRecipe.delete)
    Favorited --> Favorited: duplicate POST /favorites (created=False, flash "already in your favorites")
```

Source: `FavoriteRecipe.add()` / `FavoriteRecipe.delete()` in
`app/models/favorite_recipe.py`; routes `add_favorite` / `delete_favorite` in
`app/routes/favorites.py`.

## 2. Pantry Capacity (`PantryItem`)

Tracks how many ingredients are currently selected, bounded by `PantryItem.MAX_ITEMS`.

```mermaid
stateDiagram-v2
    [*] --> Empty

    Empty --> PartiallyFilled: PantryItem.add() (1-4 items)
    PartiallyFilled --> PartiallyFilled: PantryItem.add() (still under 5)
    PartiallyFilled --> Full: PantryItem.add() (reaches 5)
    Full --> Full: PantryItem.add() attempt raises PantryFullError (flash "Remove one before adding another")

    Full --> PartiallyFilled: PantryItem.delete()
    PartiallyFilled --> Empty: PantryItem.delete() (last item removed)
```

Source: `PantryItem.add()` / `PantryItem.delete()` in `app/models/pantry_item.py`, which
raises `PantryFullError` once `cls.query.count() >= MAX_ITEMS`.

## 3. Search Request Outcome

Tracks what happens on a single `GET /search`, since the result depends on both the
current pantry state and the MealDB API call's success or failure.

```mermaid
stateDiagram-v2
    [*] --> Idle

    Idle --> CheckingPantry: GET /search
    CheckingPantry --> EmptyPantryRejected: ingredient_names == [] (ValueError from search_by_pantry)
    CheckingPantry --> CallingMealDB: ingredient_names non-empty

    CallingMealDB --> ResultsShown: find_recipes_by_ingredients() succeeds
    CallingMealDB --> ApiErrorShown: MealDBError raised (flash "Couldn't reach the recipe service")

    EmptyPantryRejected --> Idle: flash shown, page rendered
    ResultsShown --> Idle: recipe cards rendered
    ApiErrorShown --> Idle: page rendered with empty results
```

Source: `search_page()` in `app/routes/search.py`; `search_by_pantry()` in
`app/services/pantry_search.py`; `MealDBError` in `app/services/exceptions.py`.
