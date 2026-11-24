# Acceptance Testcase: Find and Save a Recipe From Pantry Ingredients

## Preconditions

- The dev server is running: `py run.py`, browser pointed at `http://127.0.0.1:5000/`.
- The pantry and favorites are both empty (fresh database, or delete everything currently
  in them from the Search page first).

## Testcase Steps

| # | Action | Expected Result | Screenshot |
|---|--------|------------------|------------|
| 1 | Open the Dashboard (`/`) | Shows "0" ingredients selected, "0" saved favorites, and nav links to Dashboard / Search / Favorites | ![](screenshots/01_dashboard_empty.png) |
| 2 | Go to Search (`/search`) | Empty ingredient picker, message "Add ingredients above to see matching recipes." | ![](screenshots/02_search_empty.png) |
| 3 | Type "chick" into the ingredient box | Autocomplete dropdown appears below the input showing matches (e.g. "Chicken", "Chicken Breast") | ![](screenshots/03_autocomplete_dropdown.png) |
| 4 | Click "Chicken" in the dropdown (or type it and press Add) | Page reloads; a "Chicken" chip appears; **flash banner**: "Added Chicken." | ![](screenshots/04_ingredient_added_flash.png) |
| 5 | Search results below the picker | One or more recipe cards appear, each with an image, title, and a "Save to favorites" button | ![](screenshots/05_search_results.png) |
| 6 | Click a recipe card's image/title | Navigates to that recipe's detail page: image, category/area, ingredient list with measurements, full instructions | ![](screenshots/06_recipe_detail.png) |
| 7 | Click "Save to favorites" on the detail page | Redirects back to Search; **flash banner**: "Saved `<recipe title>` to favorites."; the button on the detail page (if revisited) now shows a disabled "Saved" indicator instead | ![](screenshots/07_save_favorite_flash.png) |
| 8 | Go to Favorites (`/favorites`) | The saved recipe appears as a card with a "Remove" button | ![](screenshots/08_favorites_page.png) |
| 9 | Try adding the same ingredient ("Chicken") again from Search | **Flash banner**: "Chicken is already in your list."; no duplicate chip is created | ![](screenshots/09_duplicate_ingredient_flash.png) |
| 10 | Add 4 more distinct ingredients (5 total), then try adding a 6th | **Flash banner**: "You can only have up to 5 ingredients. Remove one before adding another."; the 6th ingredient is not added | ![](screenshots/10_max_ingredients_flash.png) |
| 11 | Remove one ingredient chip, then remove all remaining chips | Pantry returns to empty; Search page again shows "Add ingredients above to see matching recipes." | ![](screenshots/11_pantry_emptied.png) |
| 12 | Return to Favorites and click "Remove" on the saved recipe | **Flash banner**: "Removed from favorites."; the favorites list shows "No favorites yet." | ![](screenshots/12_favorite_removed.png) |

## Edge Cases Covered Separately

These are easiest to capture as their own one-off screenshots rather than part of the main
flow above, since each requires a specific setup (e.g. simulating an API failure):

| Scenario | How to trigger it | Screenshot |
|----------|--------------------|------------|
| Searching with an empty pantry | Visit `/search` with no ingredients added | covered by step 2 above |
| Recipe detail for a deleted/invalid recipe ID | Visit `/recipes/0` directly in the browser | ![](screenshots/14_recipe_not_found_flash.png) |
