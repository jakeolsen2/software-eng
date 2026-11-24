# CRITICAL: Pages — Recipe Finder (Flask)

**MANDATORY:** Build out the real content for each page on top of the shared base template
from `05_base_template.md`, wired to the routes from `04_routes.md`.

---

### 1. Required Pages

- **Dashboard** — a landing page giving an overview (e.g. counts of pantry items and saved
  favorites), with links into the other pages.
- **Pantry page** — lists current pantry items; provides a form to add a new ingredient and
  a control to delete an existing one.
- **Search results page** — triggers a search against the current pantry and displays the
  matching recipes as a grid of cards (image, title). Each card must include an option to
  save that recipe to favorites.
- **Favorites page** — lists saved recipes as cards (image, title) with an option to remove
  each one.

---

### 2. Constraints

- Every page must extend `base.html` from the previous increment; do not introduce a second,
  divergent layout.
- Every page must be rendered by the routes already created in `04_routes.md` — do not
  introduce new URLs for this; wire templates into the existing route handlers
  (`render_template` from inside the existing view functions).
- Use flash messages (via the shared flash region) to confirm successful adds/deletes/saves
  and to surface the edge cases already handled in the routes (empty pantry, MealDB failure,
  not-found deletes, duplicate favorites) — the user should see a clear message for every one
  of those cases, not a blank page or a crash.
- A recipe already in favorites must render differently on the search page than one that
  isn't (e.g. a disabled "Saved" indicator instead of a save button) — do not allow saving
  the same recipe twice from the UI.

---

### 3. Deliverables for This Increment

- `app/templates/dashboard.html`, `pantry.html`, `search.html`, `favorites.html`.
- Any template-only CSS additions needed for forms, item lists, and recipe card grids, added
  to the shared stylesheet from the previous increment.

---

### 4. Verification

- Adding an ingredient on the pantry page immediately shows it in the list with a success
  flash message; deleting it removes it with its own flash message.
- Searching with an empty pantry shows the empty-pantry message from the route, not a blank
  grid or an error page.
- Searching with ingredients in the pantry (MealDB service mocked for the test) renders one
  card per matching recipe, each with a working "save to favorites" control.
- Saving a recipe from the search page makes it appear on the favorites page; removing it
  from the favorites page removes it from both views.

---

# CRITICAL (REPEAT): Pages

**MANDATORY:** Every page extends the shared base template and renders through the existing
routes. Every edge case the routes already handle must be visibly communicated to the user
via the flash-message region, not silently swallowed.
