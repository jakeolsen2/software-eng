# CRITICAL: Recipe Detail View — Recipe Finder (Flask)

**MANDATORY:** Make every recipe card clickable and add the detail view it links to. Build
on the search and favorites pages from `06_pages.md` and the recipe-details function from
`03_mealdb_service.md`.

---

### 1. Required Behavior

- Every recipe card shown on the search results page, and every recipe card shown on the
  favorites page, must be clickable and navigate to a detail view for that specific recipe.
- The detail view must call the single-recipe-details function from the MealDB service
  module and render: the recipe's image, its ingredient list (with measurements), its full
  instructions, and a link to a video if one is available.
- The option to save the recipe to favorites must also be present on the detail view itself,
  not only on the card that linked to it. If the recipe is already a favorite, the detail
  view must reflect that (e.g. a disabled "Saved" indicator) instead of offering to save it
  again.

---

### 2. Constraints

- The detail view must extend the shared base template; it is a page like any other, not a
  modal or popup, unless a popup/modal is explicitly requested instead.
- The save/remove controls on the detail view must reuse the same route-level logic as the
  save/remove controls elsewhere (no duplicate favorite-handling logic introduced here).
- Handle a recipe ID that no longer exists, and a MealDB service failure while loading the
  detail view, the same way other MealDB-facing routes do: a clear flash message and a
  redirect back to search, not a crash.

---

### 3. Deliverables for This Increment

- A route and template for the single-recipe detail view.
- Updated search and favorites templates so each card links to that detail view.

---

### 4. Verification

- Clicking a card on the search results page opens the detail view for that exact recipe
  (matching title, image, ingredients, and instructions).
- Clicking a card on the favorites page opens the same detail view for that recipe.
- Saving a recipe from the detail view makes it appear on the favorites page; if it's already
  a favorite, the detail view shows it as saved instead of offering to save it again.
- Requesting the detail view for a recipe ID that doesn't exist, and for a recipe ID while
  the MealDB service is simulated as failing, both redirect back to search with a clear flash
  message rather than crashing.

---

# CRITICAL (REPEAT): Recipe Detail View

**MANDATORY:** Every card, on every page that shows one, must be clickable into this detail
view, and the save-to-favorites option must exist on the detail view itself.
