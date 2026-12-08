# Recipe Finder — Module of Thought Prompts

This directory contains **Module of Thought (MoT)** prompts for an AI coding agent to build the
**Recipe Finder** application: a Flask web app that finds recipes a user can make from
ingredients they already have on hand, using **TheMealDB** API.

## Source Documents

See the parent `context/` folder for the material these prompts were generated from:

- **../RecipeFinderReqPrompt.txt** — Full requirements (project skeleton, data layer,
  recipe service, routes, templates, pages, recipe detail view, test coverage).
- **../GUI_mockups.md** — ASCII mockups of every page (dashboard, search, favorites,
  recipe detail) used as a visual reference while writing the prompts below.
- **../promptForPromptGenRecipeFinder.txt** — The meta-prompt that, given the two files
  above, generates this directory's numbered prompts.
- **README.md** (this file) — MoT methodology, prompt index, execution order.

## Prompt Conventions

Each prompt uses:

- **Sandwich method:** Critical requirements at the **beginning and end**.
- **Attention anchoring:** **MANDATORY** and **CRITICAL** directives.
- **Visual emphasis:** Bold, code blocks, `###` section headers.
- **Selective context:** Only the information needed for that increment.

## Execution Order

| Order | File | Purpose |
|-------|------|---------|
| 0 | `00_master_context.md` | Load first; persistent context, stack choices, prompt index |
| 1 | `01_app_skeleton.md` | App factory, settings, run script, database connection |
| 2 | `02_data_layer.md` | PantryItem and FavoriteRecipe models |
| 3 | `03_mealdb_service.md` | Standalone TheMealDB API module |
| 4 | `04_routes.md` | Home, pantry, search, and favorites routes |
| 5 | `05_base_template.md` | Shared base template, navigation, flash messages |
| 6 | `06_pages.md` | Dashboard, pantry, search, and favorites pages |
| 7 | `07_recipe_detail.md` | Clickable recipe cards and recipe detail view |
| 8 | `08_pytest_suite.md` | Model, service, and route test coverage |
| 9 | `09_srp_ocp_refactor.md` | Split models/mealdb/routes into SRP-focused files; add an OCP seam for the recipe provider |

Run prompts in numeric order. Each one depends on the deliverables of the ones before it:
the data layer (2) must exist before the service module (3); the service module and data
layer must both exist before routes (4); routes must exist before any template work (5-7);
the full app (1-7) should exist before the test suite (8); and the test suite (8) must exist
before the refactor (9), since 9 is verified by that same suite still passing.

## Usage

1. Open **00_master_context.md** and load its context at session start.
2. Run **01_app_skeleton.md** to stand up the project skeleton.
3. Run **02** through **07** in order, one prompt per increment.
4. Run **08_pytest_suite.md** once the application itself is complete.
5. Run **09_srp_ocp_refactor.md** last, to split `models.py`, `mealdb.py`, and
   `routes/pages.py` into focused files and verify nothing broke using the suite from 08.
