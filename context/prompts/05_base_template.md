# CRITICAL: Shared Base Template — Recipe Finder (Flask)

**MANDATORY:** Create one shared base template that every page in the application extends.
This increment is layout only — individual page content comes in `06_pages.md`.

---

### 1. Required Template

Create `app/templates/base.html` containing:

- A navigation bar with links to the dashboard, pantry, search, and favorites pages.
- A dedicated region that renders any flash messages currently queued (`get_flashed_messages`),
  styled distinctly per category (e.g. success, error, info, warning).
- A `content` block that child templates override with their page-specific markup.

---

### 2. Constraints

- Every page template created in this or any later increment must `{% extends "base.html" %}`
  rather than duplicating the navigation or flash-message markup.
- Add one shared stylesheet (`app/static/css/...`) linked from the base template so every
  page that extends it automatically gets a consistent look (colors, spacing, typography) —
  do not let individual pages define their own competing layout styles.
- Do not build out the dashboard, pantry, search, or favorites page content in this
  increment — only the shared shell.

---

### 3. Deliverables for This Increment

- `app/templates/base.html`.
- `app/static/css/...` with baseline shared styling.
- Routes that currently exist should render a minimal page extending this base template just
  to prove the layout works end to end (a heading is enough; full content is a later prompt).

---

### 4. Verification

- Every route renders a page containing the navigation bar with links to all four
  destinations.
- Flashing a message in one request and following the redirect must display that message,
  with the category reflected in its styling, exactly once.
- The same visual shell (nav bar placement, colors, fonts) must be identical across every
  page that currently exists.

---

# CRITICAL (REPEAT): Shared Base Template

**MANDATORY:** One base template, one shared stylesheet, every page extends it. No
page-specific navigation or flash-message markup duplicated anywhere else.
