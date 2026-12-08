from unittest.mock import patch

from app.services import MealDBError


def meal(meal_id, name="Teriyaki Chicken"):
    return {"idMeal": meal_id, "strMeal": name, "strMealThumb": "http://img/x.jpg"}


def add_ingredient(client, name):
    return client.post("/pantry", data={"name": name}, follow_redirects=True)


# dashboard

def test_dashboard_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Dashboard" in response.data


def test_dashboard_counts_update_as_things_get_added(client):
    add_ingredient(client, "Chicken")
    client.post(
        "/favorites",
        data={"recipe_id": "1", "title": "Dish", "image_url": ""},
        follow_redirects=True,
    )

    page = client.get("/").get_data(as_text=True)

    assert ">1<" in page 


# pantry (add / delete, lives on the search page now)

def test_adding_an_ingredient_shows_up_as_a_chip(client):
    response = add_ingredient(client, "Garlic")

    assert response.status_code == 200
    assert "Garlic" in response.get_data(as_text=True)


def test_adding_with_a_blank_name_is_rejected(client):
    response = client.post("/pantry", data={"name": "   "}, follow_redirects=True)

    assert "Enter an ingredient name" in response.get_data(as_text=True)


def test_cant_add_more_than_five_ingredients(client):
    for name in ["Chicken", "Onion", "Garlic", "Tomato", "Rice"]:
        add_ingredient(client, name)

    response = add_ingredient(client, "Basil")
    body = response.get_data(as_text=True)

    assert "Basil" not in body
    assert "Remove one before adding another" in body


def test_adding_a_duplicate_ingredient_doesnt_add_it_twice(client):
    add_ingredient(client, "Chicken")
    response = add_ingredient(client, "Chicken")

    assert "already in your list" in response.get_data(as_text=True)


def test_deleting_an_ingredient(client):
    add_ingredient(client, "Chicken")

    from app.models import PantryItem

    item = PantryItem.query.filter_by(name="Chicken").first()
    response = client.post(f"/pantry/{item.id}/delete", follow_redirects=True)

    assert "Chicken" not in response.get_data(as_text=True)


def test_deleting_an_ingredient_that_isnt_there(client):
    response = client.post("/pantry/999/delete", follow_redirects=True)

    assert "already been removed" in response.get_data(as_text=True) or "already removed" in response.get_data(as_text=True)


# search

def test_search_page_with_no_ingredients_doesnt_call_the_api(client):
    with patch("app.routes.search.search_by_pantry") as mocked:
        response = client.get("/search")

        mocked.assert_not_called()
        assert "Add ingredients" in response.get_data(as_text=True)


def test_search_shows_recipe_cards_when_there_are_results(client):
    add_ingredient(client, "Chicken")

    with patch("app.routes.search.search_by_pantry", return_value=[meal("111")]):
        response = client.get("/search")

    body = response.get_data(as_text=True)
    assert "Teriyaki Chicken" in body
    assert "Save to favorites" in body


def test_search_marks_already_favorited_recipes_as_saved(client):
    add_ingredient(client, "Chicken")
    client.post(
        "/favorites",
        data={"recipe_id": "111", "title": "Teriyaki Chicken", "image_url": "http://img/x.jpg"},
        follow_redirects=True,
    )

    with patch("app.routes.search.search_by_pantry", return_value=[meal("111")]):
        response = client.get("/search")

    body = response.get_data(as_text=True)
    assert ">Saved<" in body
    assert "Save to favorites" not in body


def test_search_handles_the_api_going_down(client):
    add_ingredient(client, "Chicken")

    with patch("app.routes.search.search_by_pantry", side_effect=MealDBError("down for maintenance")):
        response = client.get("/search")

    assert "Couldn" in response.get_data(as_text=True)
    assert response.status_code == 200


def test_ingredient_suggestions_endpoint(client):
    with patch("app.routes.pantry.search_ingredient_names", return_value=["Chicken", "Chicken Breast"]):
        response = client.get("/ingredients/suggestions?q=chick")

    assert response.get_json() == {"suggestions": ["Chicken", "Chicken Breast"]}


def test_ingredient_suggestions_endpoint_fails_quietly(client):
    with patch("app.routes.pantry.search_ingredient_names", side_effect=MealDBError("down")):
        response = client.get("/ingredients/suggestions?q=chick")

    assert response.status_code == 200
    assert response.get_json() == {"suggestions": []}


# favorites

def test_saving_a_favorite(client):
    response = client.post(
        "/favorites",
        data={"recipe_id": "111", "title": "Teriyaki Chicken", "image_url": "http://img/x.jpg"},
        follow_redirects=True,
    )

    assert "Saved Teriyaki Chicken" in response.get_data(as_text=True)

    favorites_page = client.get("/favorites").get_data(as_text=True)
    assert "Teriyaki Chicken" in favorites_page


def test_saving_a_favorite_missing_fields(client):
    response = client.post("/favorites", data={"title": "No id given"}, follow_redirects=True)

    assert "missing info" in response.get_data(as_text=True)


def test_saving_the_same_favorite_twice(client):
    client.post("/favorites", data={"recipe_id": "111", "title": "Teriyaki Chicken"}, follow_redirects=True)
    response = client.post("/favorites", data={"recipe_id": "111", "title": "Teriyaki Chicken"}, follow_redirects=True)

    assert "already in your favorites" in response.get_data(as_text=True)


def test_removing_a_favorite(client):
    client.post("/favorites", data={"recipe_id": "111", "title": "Teriyaki Chicken"}, follow_redirects=True)

    from app.models import FavoriteRecipe

    favorite = FavoriteRecipe.query.filter_by(recipe_id="111").first()
    response = client.post(f"/favorites/{favorite.id}/delete", follow_redirects=True)

    assert "Teriyaki Chicken" not in response.get_data(as_text=True)


def test_removing_a_favorite_that_was_already_gone(client):
    response = client.post("/favorites/999/delete", follow_redirects=True)

    assert "already removed" in response.get_data(as_text=True)


def test_empty_favorites_page_has_a_helpful_message(client):
    response = client.get("/favorites")

    assert "No favorites yet" in response.get_data(as_text=True)

# recipe detail

def test_recipe_detail_page(client):
    details = {
        "idMeal": "111",
        "strMeal": "Teriyaki Chicken",
        "strMealThumb": "http://img/x.jpg",
        "strCategory": "Chicken",
        "strArea": "Japanese",
        "strInstructions": "Cook the chicken.",
        "strIngredient1": "Chicken",
        "strMeasure1": "500g",
    }

    with patch("app.routes.recipes.get_recipe_details", return_value=details):
        response = client.get("/recipes/111")

    body = response.get_data(as_text=True)
    assert "Teriyaki Chicken" in body
    assert "Cook the chicken." in body
    assert "500g" in body and "Chicken" in body


def test_recipe_detail_shows_saved_when_its_already_a_favorite(client):
    client.post("/favorites", data={"recipe_id": "111", "title": "Teriyaki Chicken"}, follow_redirects=True)

    details = {"idMeal": "111", "strMeal": "Teriyaki Chicken"}
    with patch("app.routes.recipes.get_recipe_details", return_value=details):
        response = client.get("/recipes/111")

    assert ">Saved<" in response.get_data(as_text=True)


def test_recipe_detail_redirects_when_recipe_doesnt_exist(client):
    with patch("app.routes.recipes.get_recipe_details", return_value=None):
        response = client.get("/recipes/0", follow_redirects=True)

    assert "couldn" in response.get_data(as_text=True).lower()


def test_recipe_detail_redirects_when_the_api_is_down(client):
    with patch("app.routes.recipes.get_recipe_details", side_effect=MealDBError("down")):
        response = client.get("/recipes/111", follow_redirects=True)

    assert response.status_code == 200
    assert "Couldn" in response.get_data(as_text=True)
