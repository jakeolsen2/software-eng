# CRITICAL: Pytest Coverage — Recipe Finder (Flask)

**MANDATORY:** Add automated test coverage for the completed application: models, the MealDB
service module, and the routes end to end. Run this increment only after `01` through `07`
are complete.

---

### 1. Required Coverage

- **Models** (`app/models.py`) — tests for `PantryItem` and `FavoriteRecipe`: creating,
  deleting, duplicate handling, any capacity limit, and `to_dict()` output for both.
- **MealDB service module** (`app/mealdb.py`) — tests for the ingredient-search function, the
  recipe-details function, and the one custom exception type, with the real network call
  mocked out. Must cover: successful responses, an HTTP failure, a malformed JSON response,
  and the empty-input case.
- **Routes** — end-to-end tests using Flask's test client covering every route and the edge
  cases already required of them (empty pantry search, MealDB failure during search,
  not-found deletes, duplicate favorites, and the recipe detail view's not-found and
  API-failure cases).

---

### 2. Constraints

- **CRITICAL:** Tests must never make a real network call to TheMealDB. Mock
  `requests.get` (or the MealDB module's public functions, for route-level tests) in every
  test that would otherwise trigger one.
- **CRITICAL:** Tests must run against an in-memory database, never the project's real local
  database file. Use a test-only configuration pointing `SQLALCHEMY_DATABASE_URI` at
  `sqlite:///:memory:`.
- Provide shared fixtures (app, client, and any per-test cleanup needed — e.g. resetting any
  in-memory cache used by the MealDB module) rather than repeating setup in every test file.
- Tests should be organized by what they cover (models, service module, routes) rather than
  mixed together in one file.

---

### 3. Deliverables for This Increment

- A fixtures module providing an `app` fixture (in-memory database, test configuration) and a
  `client` fixture derived from it.
- One test file for the models, one for the MealDB service module, and one for the routes.
- Any configuration needed to run the suite with a single command (e.g. a pytest config file).

---

### 4. Verification

- The full suite passes with a single command.
- No test in the suite makes a real HTTP request — confirm by asserting the mocked
  `requests.get` (or equivalent) is called the expected number of times, including zero
  times for paths that should short-circuit before ever reaching the network.
- Deleting the suite's database setup and rerunning it must not touch or require the
  project's real local database file.

---

# CRITICAL (REPEAT): Pytest Coverage

**MANDATORY:** No real network calls, no real database, fixtures shared across test files.
Every edge case already required of the models, service module, and routes must have a
corresponding test asserting it.
