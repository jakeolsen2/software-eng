# CRITICAL: Data Layer — Recipe Finder (Flask)

**MANDATORY:** Add the two database models for Recipe Finder. Build on the skeleton from
`01_app_skeleton.md`; do not re-create or restructure it.

---

### 1. Required Models

Create `app/models.py` with two SQLAlchemy models:

- **PantryItem** — an ingredient the user currently has on hand. Holds a `name` and a
  `quantity`.
- **FavoriteRecipe** — a recipe the user has saved. Caches the recipe's `recipe_id`,
  `title`, and `image_url` so the recipe can be displayed again without calling TheMealDB
  API a second time.

---

### 2. Constraints

- Both models must be registered with the shared `db` instance from `app/extensions.py`.
- Both models must expose a `to_dict()` instance method returning a plain dictionary of
  their fields, for reuse in templates and tests later.
- `create_app()` must import `app/models.py` before calling `db.create_all()`, otherwise the
  tables will never be created.
- Do not add routes, templates, or any MealDB API code in this increment — those come later.

---

### 3. Deliverables for This Increment

- `app/models.py` containing `PantryItem` and `FavoriteRecipe`.
- An updated `app/__init__.py` that imports `app.models` inside the app-context block before
  `db.create_all()`.

---

### 4. Verification

- Inside an app context, `db.create_all()` must create both tables with no errors.
- Creating a `PantryItem` and a `FavoriteRecipe`, committing them, and calling `to_dict()` on
  each must return a plain dictionary containing every field that was set (no SQLAlchemy
  objects or extra internal attributes leaking into the dictionary).

---

# CRITICAL (REPEAT): Data Layer

**MANDATORY:** Every model added here or in any later increment must have a `to_dict()`
method. This convention must not be skipped for convenience.
