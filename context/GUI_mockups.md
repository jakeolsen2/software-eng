# ASCII GUI mockups for Recipe Finder (Flask / Jinja templates)

ASCII mockups for the four pages described in the requirements: Dashboard, Search, Favorites,
and Recipe Detail. Every page shares the same navigation bar and flash-message region from
the base template.

## 1. Dashboard (`/`)

```
┌───────────────────────────────────────────────────────────────┐
│ Recipe Finder        Dashboard   Search   Favorites            │
├───────────────────────────────────────────────────────────────┤
│                                                                 │
│  Dashboard                                                      │
│  Welcome to Recipe Finder. Use the navigation above to manage   │
│  your pantry, search for recipes, and view your favorites.      │
│                                                                 │
│  ┌───────────────────┐  ┌───────────────────┐                  │
│  │        3          │  │        2          │                  │
│  │ Ingredients        │  │ Saved favorites    │                  │
│  │ selected            │  │                    │                  │
│  │ Add ingredients &   │  │ View favorites     │                  │
│  │ search recipes      │  │                    │                  │
│  └───────────────────┘  └───────────────────┘                  │
│                                                                 │
└───────────────────────────────────────────────────────────────┘
```


## 2. Search (`/search`) — combined ingredient picker + results

```
┌───────────────────────────────────────────────────────────────┐
│ Recipe Finder        Dashboard   Search   Favorites            │
├───────────────────────────────────────────────────────────────┤
│                                                                 │
│  [ flash message: "Added Chicken." ]                            │
│                                                                 │
│  Search                                                         │
│  Pick up to 5 ingredients you have on hand, then see what you   │
│  can make.                                                      │
│                                                                 │
│  ( Chicken x ) ( Onion x ) ( Garlic x )                         │
│                                                                 │
│  ┌─────────────────────────────────┐  ┌──────┐                 │
│  │ chi                             │  │ Add  │                 │
│  └─────────────────────────────────┘  └──────┘                 │
│  ┌─────────────────────────────────┐                           │
│  │ Chicken                        │  <- autocomplete dropdown   │
│  │ Chicken Breast                  │                           │
│  │ Chickpeas                       │                           │
│  └─────────────────────────────────┘                           │
│                                                                 │
│  ───────────────────────────────────────────────────────────    │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ [img]        │  │ [img]        │  │ [img]        │          │
│  │ Chicken Soup │  │ Garlic Rice  │  │ Onion Tart   │          │
│  │ [Save to     │  │ [  Saved  ]  │  │ [Save to     │          │
│  │  favorites]  │  │  (disabled)  │  │  favorites]  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│                                                                 │
└───────────────────────────────────────────────────────────────┘
```

**Variant: pantry at the 5-ingredient cap**

```
  ( Chicken x ) ( Onion x ) ( Garlic x ) ( Tomato x ) ( Rice x )

  ┌─────────────────────────────────┐  ┌──────┐
  │                                  │  │ Add  │
  └─────────────────────────────────┘  └──────┘
  You can only pick 5 ingredients at a time. Remove one to add
  another.
```

If a 6th ingredient is actually submitted anyway, the add is rejected and a flash banner
appears on top of the page (see Flash Message Region below): `[error] You can only have up
to 5 ingredients. Remove one before adding another.`

**Variant: empty pantry**

```
  Search
  Pick up to 5 ingredients you have on hand, then see what you
  can make.

  ┌─────────────────────────────────┐  ┌──────┐
  │ Type an ingredient, e.g. chicken│  │ Add  │
  └─────────────────────────────────┘  └──────┘

  Add ingredients above to see matching recipes.
```


## 3. Favorites (`/favorites`)

```
┌───────────────────────────────────────────────────────────────┐
│ Recipe Finder        Dashboard   Search   Favorites            │
├───────────────────────────────────────────────────────────────┤
│                                                                 │
│  Favorites                                                      │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐                            │
│  │ [img]        │  │ [img]        │                            │
│  │ Chicken Soup │  │ Garlic Rice  │                            │
│  │ [  Remove  ] │  │ [  Remove  ] │                            │
│  └──────────────┘  └──────────────┘                            │
│                                                                 │
└───────────────────────────────────────────────────────────────┘
```

**Variant: no favorites yet**

```
  Favorites
  No favorites yet. Save recipes from the search page to see them
  here.
```


## 4. Recipe Detail (`/recipes/<id>`)

```
┌───────────────────────────────────────────────────────────────┐
│ Recipe Finder        Dashboard   Search   Favorites            │
├───────────────────────────────────────────────────────────────┤
│                                                                 │
│  <- Back to search                                               │
│                                                                 │
│  Chicken Soup                                                   │
│  Chicken · American                                              │
│                                                                 │
│  ┌─────────────────────────┐                                   │
│  │                         │                                   │
│  │        [ image ]        │                                   │
│  │                         │                                   │
│  └─────────────────────────┘                                   │
│                                                                 │
│  [ Save to favorites ]   <- or [ Saved ] (disabled) if already  │
│                             favorited                            │
│                                                                 │
│  Ingredients                                                     │
│  • 500g Chicken                                                 │
│  • 1 Onion                                                       │
│  • 2 tbsp Soy Sauce                                              │
│                                                                 │
│  Instructions                                                    │
│  Cook the chicken in a pot with water, onion, and seasoning...  │
│                                                                 │
│  Watch on YouTube                                                │
│                                                                 │
└───────────────────────────────────────────────────────────────┘
```


## Flash Message Region (shared across all pages)

Actual messages produced by `app/routes/pages.py`, one per category:

```
┌───────────────────────────────────────────────────────────────┐
│ [success] Added Chicken.                                        │
│ [error]   You can only have up to 5 ingredients. Remove one     │
│           before adding another.                                │
│ [info]    Teriyaki Chicken is already in your favorites.        │
│ [warning] That ingredient was already removed.                  │
└───────────────────────────────────────────────────────────────┘
```

Note: an empty pantry on `/search` does **not** produce a flash message — it's handled
entirely by the static "Add ingredients above to see matching recipes." text shown in the
empty-pantry variant above, since the search call is skipped before any flash-worthy error
could occur.
