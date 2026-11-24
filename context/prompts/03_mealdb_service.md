# CRITICAL: TheMealDB Service Module — Recipe Finder (Flask)

**MANDATORY:** Create a standalone module that owns every call to TheMealDB's API. No other
file in the project may call `requests` against TheMealDB directly, now or in any later
increment.

---

### 1. Required Module

Create `app/mealdb.py` with:

- A function that takes a list of ingredient names and returns the recipes that use all of
  them. **CRITICAL:** TheMealDB's free tier only filters by one ingredient per call — there
  is no multi-ingredient filter endpoint on the free tier. Implement this by calling the
  filter endpoint once per ingredient and combining the per-ingredient result sets (keep
  only the recipes that show up in every one of them).
- A function that takes a single recipe ID and returns that recipe's full details (or `None`
  if the ID does not exist).
- **One** custom exception class, raised whenever a call to TheMealDB fails for any reason:
  network error, non-2xx HTTP status, or a response body that isn't valid JSON. Callers
  outside this module should only ever need to catch this one exception type, never a raw
  `requests` exception.

---

### 2. Constraints

- This module must read the MealDB base URL and API key from the app's configuration
  (`current_app.config`), not from hardcoded values.
- Do not mix any Flask route/view code into this module — it must be importable and usable
  independent of any specific route.
- Do not implement UI, routes, or templates in this increment.

---

### 3. Deliverables for This Increment

- `app/mealdb.py` with the two functions and the one custom exception class described above.

---

### 4. Verification

- Calling the ingredient-search function with a single ingredient against the real API
  (or a mocked response) must return a non-empty list of recipes for a common ingredient
  (e.g. "chicken_breast").
- Calling it with two ingredients must return only recipes that use both.
- Calling the recipe-details function with a known recipe ID must return a dictionary
  containing that recipe's title and instructions; calling it with a bogus ID must return
  `None` rather than raising.
- Simulating a network failure (e.g. a connection error) must raise the one custom exception
  type, not an unhandled `requests` exception.

---

# CRITICAL (REPEAT): TheMealDB Service Module

**MANDATORY:** All TheMealDB API access funnels through this module, and all failure modes
funnel through the one custom exception type it defines. No exceptions to this rule in any
later increment.
