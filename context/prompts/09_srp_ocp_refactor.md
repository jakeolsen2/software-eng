
# CRITICAL: SRP/OCP Refactor — Recipe Finder (Flask)

**MANDATORY:** Refactor the completed application's three largest modules —
`app/models.py`, `app/mealdb.py`, and `app/routes/pages.py` — into focused files that each
have a single reason to change, and introduce an abstraction that lets the recipe API be
swapped later without editing existing callers. Run this increment only after `01` through
`08` are complete. This increment must not change any route's URL, any template, or any
test's observable behavior — it is a structural refactor, not a feature change.

---

### 1. Required Restructuring

- **Model layer (SRP):** Split `app/models.py` into an `app/models/` package with one file
  per model (`pantry_item.py`, `favorite_recipe.py`) plus a file for the shared
  `PantryFullError` exception. `app/models/__init__.py` must re-export `PantryItem`,
  `FavoriteRecipe`, and `PantryFullError` so every existing `from app.models import ...`
  statement elsewhere in the app continues to work unchanged.
- **Service layer (SRP + OCP):** Split `app/mealdb.py` into an `app/services/` package:
  - A module holding only the custom exception type.
  - A module holding only the low-level HTTP client: building the URL, calling `requests`,
    and converting any transport failure into the custom exception. No recipe- or
    ingredient-specific logic belongs here.
  - **CRITICAL (OCP):** An abstract base class defining the interface every recipe data
    source must implement (searching by ingredients, fetching one recipe's details, listing
    all known ingredients, searching ingredient names). This is the seam that lets a
    different recipe API be added later as a new subclass, without modifying this
    interface, the routes that depend on it, or any other existing provider.
  - A concrete implementation of that interface for TheMealDB, built on the HTTP client,
    containing the ingredient call-and-intersect search and the ingredient-name cache.
  - A module holding the pantry-emptiness business rule, written against the abstract
    interface rather than against the concrete MealDB implementation.
  - A module holding the pure recipe-ingredient formatting helper.
  - A package `__init__.py` that is the **only** module anything outside `app/services` is
    allowed to import from, exposing a default provider instance and the same function
    names the rest of the app already calls.
- **Routes (SRP):** Split `app/routes/pages.py` into one module per resource (dashboard,
  pantry, search, recipe detail, favorites). All of them must register their routes on the
  **same** blueprint instance so every existing endpoint name (and therefore every
  `url_for(...)` call in every template) keeps working without template changes.

---

### 2. Constraints

- **CRITICAL:** No route path, HTTP method, endpoint name, or template file may change as a
  result of this refactor. This is a reorganization of where code lives, not a behavior
  change.
- **CRITICAL:** Nothing outside `app/services` may import from the HTTP-client module or the
  concrete MealDB-provider module directly. All outside access goes through
  `app/services/__init__.py`.
- Do not introduce a second concrete provider implementation in this increment — only the
  abstract interface and the one TheMealDB implementation. Adding a second provider is out
  of scope.
- Do not change any model's columns, any route's validation rules, or any template's markup.

---

### 3. Deliverables for This Increment

- `app/models/` package replacing `app/models.py`, with `PantryItem`, `FavoriteRecipe`, and
  `PantryFullError` all still importable exactly as they were before.
- `app/services/` package replacing `app/mealdb.py`, with the abstract provider interface,
  the TheMealDB client, the TheMealDB provider implementation, the pantry-search rule, the
  formatting helper, and a package `__init__.py` exposing a default provider plus the same
  function names routes already call.
- `app/routes/` populated with one module per resource, all sharing one blueprint, replacing
  `app/routes/pages.py`.
- Every existing test updated to import from and patch the new module locations instead of
  the deleted ones — no test's assertions or intent may change, only the import/patch paths.

---

### 4. Verification

- The full existing pytest suite passes, unchanged in what it asserts, after updating only
  import paths and mock-patch targets.
- `flask routes` (or an equivalent route listing) shows the exact same set of URLs, methods,
  and endpoint names as before the refactor.
- Every template renders without a `url_for` lookup error.
- Grepping the codebase for `requests.get` finds exactly one call site, inside the new HTTP
  client module.
- A reviewer can point to the one abstract interface and confirm the TheMealDB provider is
  its only concrete implementation, and that routes import the provider only through
  `app/services/__init__.py`.

---

# CRITICAL (REPEAT): SRP/OCP Refactor

**MANDATORY:** Every model lives in its own file, every piece of MealDB-specific HTTP logic
is reachable only through the abstract `RecipeProvider` interface, and every route module
shares one blueprint so no URL or template breaks. No behavior change — the full existing
test suite must pass with only import and patch-target updates.
