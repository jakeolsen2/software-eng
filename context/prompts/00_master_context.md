# CRITICAL: Master Context — Recipe Finder (Flask)

**MANDATORY:** Load this context before running any numbered prompt in this directory. It
describes persistent facts about the project that apply to every increment.

---

### 1. Project Summary

Recipe Finder is a Flask web application. A user maintains a short list of ingredients they
currently have on hand (their "pantry") and the app searches **TheMealDB** API for recipes
that use those ingredients. Matching recipes can be saved as favorites so they can be
revisited without calling the API again.

---

### 2. Fixed Technology Choices

- **Framework:** Flask, using the application factory pattern (`create_app`).
- **Database:** SQLAlchemy ORM via Flask-SQLAlchemy. SQLite is acceptable for local
  development; the connection string must come from configuration, never hardcoded.
- **External API:** TheMealDB (`https://www.themealdb.com/api.php`). The free test API key
  only supports filtering recipes by **one ingredient per request** — there is no
  multi-ingredient filter on the free tier.
- **Templates:** Jinja2, server-rendered HTML (no separate JS frontend framework).
- **Tests:** pytest, with the real network and the real database both excluded from the
  test run (mocks and an in-memory database respectively).

---

### 3. Fixed Project Layout

```
app/
├── __init__.py       # create_app()
├── config.py         # settings: secret key, database URI, MealDB API key
├── extensions.py      # shared SQLAlchemy db instance
├── models.py          # PantryItem, FavoriteRecipe
├── mealdb.py           # all TheMealDB API calls live here, nowhere else
├── routes/             # one module per route group
├── templates/           # Jinja templates, one shared base template
└── static/             # css/js
tests/
docs/
```

---

### 4. Non-Negotiable Architecture Rules

**CRITICAL:** These rules apply across every increment, not just the prompt that introduces
a given file:

- Code that talks to TheMealDB API lives **only** in `app/mealdb.py`. Route handlers must
  never call `requests` directly.
- Any failure calling TheMealDB (network error, non-2xx response, bad JSON) must be caught
  inside `app/mealdb.py` and re-raised as a single custom exception type owned by that
  module. Callers outside that module should only ever need to catch that one exception type.
- Business logic — validation, persistence, lookups — lives on the model classes
  (`app/models.py`) as classmethods, not inline inside route handlers. Routes translate
  an HTTP request into a call against a model or the MealDB module, then translate the
  result back into a response.
- Every model that gets rendered in a template or compared in a test must expose a
  `to_dict()` method.
- Do not add pages, fields, routes, or dependencies beyond what the current numbered prompt
  asks for. Flag an assumption instead of silently expanding scope.

---

### 5. Prompt Index

See `README.md` in this directory for the full numbered list and execution order. Prompts
must be run in order; each depends on the deliverables of the ones before it.

---

# CRITICAL (REPEAT): Master Context

**MANDATORY:** Keep MealDB API access confined to `app/mealdb.py`, keep business logic out
of route handlers, and do not exceed the scope stated in the current numbered prompt. These
three rules override any convenience shortcut that later prompts might otherwise suggest.
