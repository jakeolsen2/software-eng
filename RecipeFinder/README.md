# Recipe Finder

A Flask web app that finds recipes you can make from ingredients you already have on hand,
using TheMealDB API.

## Running it

```bash
py -m pip install -r requirements.txt
py run.py
```

Then open `http://127.0.0.1:5000/`.

## Running the tests

```bash
py -m pytest
```

## Project Layout

```
RecipeFinder/
├── app/                 application code (see app/__init__.py for the factory)
├── tests/                 pytest suite (models, mealdb service, routes)
├── docs/                   generated deliverables: diagrams, acceptance testcases, screenshots
├── run.py                  entry point
├── requirements.txt
└── pytest.ini
```

`context/` (requirements, prompts, GUI mockups) and anything unrelated to this project live
one level up, outside this source-code folder, at `../context/`.

## Where to Find Each Archive Requirement

| # | Requirement | Location |
|---|---|---|
| 1 | Prompts | `../context/prompts/` (numbered `00`–`08` MoT prompts + `README.md`), generated from `../context/RecipeFinderReqPrompt.txt`, `../context/GUI_mockups.md`, and the meta-prompt `../context/promptForPromptGenRecipeFinder.txt` |
| 2 | Acceptance testcase execution, illustrated with screenshots | `docs/acceptance_testcases.md` (step-by-step table), images in `docs/screenshots/` |
| 3 | UML class diagram | `docs/diagrams/classes_RecipeFinder.png` (and the raw `pyreverse`-generated `.dot` file alongside it), generated directly from `app/config.py`, `app/models.py`, `app/mealdb.py` |
| 4 | System statechart diagrams | `docs/diagrams/statecharts.md` — favorite status, pantry capacity, and search request outcome, each traced to the route/model code driving it |
| 5 | Textual description of structure and critical algorithms | `docs/system_structure.md` — module responsibilities plus the MealDB ingredient-intersection algorithm that works around the one-ingredient-per-call API limit |
| 6 | Source code | This folder (`RecipeFinder/`) in its entirety |
| 7 | API docs via javadoc | Not applicable — this project is Python, not Java |
| 8 | Unit testcases for Model/Controller classes | `tests/test_models.py` (models), `tests/test_routes.py` (routes, Flask's equivalent of controllers), `tests/test_mealdb.py` (service layer) |
