# CRITICAL: Application Skeleton — Recipe Finder (Flask)

**MANDATORY:** Create only the application skeleton for Recipe Finder: a Flask app that
starts up and connects to a database. **No routes, templates, or pages in this increment.**

---

### 1. Required Structure

Create the following under the existing `app/` folder:

```
app/
├── __init__.py       # create_app(config_class) application factory
├── config.py          # Config class: SECRET_KEY, SQLALCHEMY_DATABASE_URI, MealDB settings
└── extensions.py       # a single shared SQLAlchemy db instance
run.py                   # entry point at the project root
```

---

### 2. Configuration Constraints

- `Config` must read `SECRET_KEY`, a database connection string, and a MealDB API key from
  environment variables (e.g. via `python-dotenv` and a `.env` file), each with a safe local
  default so the app runs without any manual setup.
- Provide a `.env.example` documenting the expected variables. The real `.env` file must be
  git-ignored.
- Do not hardcode any secret or connection string outside of `config.py`.

---

### 3. Application Factory Constraints

- `create_app()` must build the Flask app, load configuration, initialize the shared `db`
  extension against the app, and return the app.
- `run.py` must import `create_app`, build the app, and start the dev server when run
  directly.

---

### 4. Deliverables for This Increment

- `app/__init__.py`, `app/config.py`, `app/extensions.py`, `run.py`.
- `.env.example` and a `.gitignore` entry for `.env` and any local database file.
- A `requirements.txt` listing Flask, Flask-SQLAlchemy, python-dotenv, and requests.

---

### 5. Verification

- Running `py run.py` must start the server without errors.
- Building the app via `create_app()` and opening an app context must allow a trivial query
  (e.g. `SELECT 1`) to execute against the configured database without error.
- No HTML page, JSON response, or route should exist yet — reaching any URL other than
  startup is out of scope for this increment.

---

# CRITICAL (REPEAT): Application Skeleton

**MANDATORY:** This increment ends at "the app starts and can talk to the database." Do not
add models, routes, or templates here — those are later, separate prompts.
