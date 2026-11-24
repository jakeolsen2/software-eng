# CRITICAL: Routes — Recipe Finder (Flask)

**MANDATORY:** Wire up the routes for Recipe Finder on top of the data layer
(`02_data_layer.md`) and the service module (`03_mealdb_service.md`). Keep business logic out
of the route handlers themselves.

---

### 1. Required Routes

- **Home route** — a landing route for the application.
- **Pantry route** — supports listing, adding, and deleting `PantryItem` rows.
- **Search route** — reads the current pantry's ingredient names and calls the MealDB
  service's ingredient-search function to find matching recipes.
- **Favorites route** — supports listing, adding, and deleting `FavoriteRecipe` rows.

---

### 2. Architecture Constraint

**CRITICAL:** Routes must stay thin. Validation, persistence, and lookups belong on the
model classes as classmethods (e.g. `PantryItem.add(...)`, `PantryItem.delete(...)`,
`FavoriteRecipe.add(...)`); orchestrating the MealDB call belongs in `app/mealdb.py`. A route
handler should primarily: parse the request, call into a model or the service module, and
translate the result into a response.

---

### 3. Required Edge-Case Handling

- **Empty pantry on search:** if there are no ingredients to search with, the search route
  must respond with a clear, specific message and an appropriate status — not attempt the
  API call and not raise an unhandled exception.
- **MealDB service failure:** if the service module raises its custom exception during a
  search, the route must catch it and respond with a clear error message and an appropriate
  status — not crash or leak a stack trace.
- **Not-found deletes:** deleting a pantry item or favorite that doesn't exist must respond
  distinctly from a successful delete (e.g. a 404), not silently succeed.
- **Duplicate favorites:** saving a recipe that's already favorited must not create a
  duplicate row.

---

### 4. Deliverables for This Increment

- Route modules for home, pantry, search, and favorites, registered with the Flask app.
- Any new classmethods needed on `PantryItem` / `FavoriteRecipe` to support these routes,
  added to `app/models.py`.

---

### 5. Verification

- Listing, adding, and deleting pantry items each behave correctly, including the
  not-found-on-delete case.
- Searching with an empty pantry returns a clear error without calling the MealDB service.
- Searching with ingredients in the pantry, with the MealDB service mocked to fail, returns a
  clear error without crashing the app.
- Listing, adding (including a duplicate), and deleting favorites each behave correctly.

---

# CRITICAL (REPEAT): Routes

**MANDATORY:** No business logic inline in a route handler, and both the empty-pantry and
MealDB-failure edge cases must be handled explicitly, not left to raise unhandled exceptions.
