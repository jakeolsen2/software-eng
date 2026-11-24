from unittest.mock import patch

import pytest
import requests

from app.mealdb import (
    MealDBError,
    extract_ingredients,
    find_recipes_by_ingredients,
    get_recipe_details,
    list_all_ingredients,
    search_by_pantry,
    search_ingredient_names,
)


class FakeResponse:
    """Stand-in for requests.Response so we don't hit the network in tests."""

    def __init__(self, payload=None, status_code=200, bad_json=False):
        self.payload = payload
        self.status_code = status_code
        self.bad_json = bad_json

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code} error")

    def json(self):
        if self.bad_json:
            raise ValueError("not valid json")
        return self.payload


def meal(meal_id, name="Some Dish"):
    return {"idMeal": meal_id, "strMeal": name, "strMealThumb": "http://img/x.jpg"}


# find_recipes_by_ingredients / search_by_pantry

def test_find_recipes_with_no_ingredients_skips_the_api_entirely(app):
    with app.app_context():
        with patch("app.mealdb.requests.get") as mock_get:
            result = find_recipes_by_ingredients([])

            assert result == []
            mock_get.assert_not_called()


def test_find_recipes_intersects_results_across_ingredients(app):
    # chicken matches recipes 1 and 2, onion only matches 2 -- only 2 should
    # come back since MealDB's free tier can't filter by multiple ingredients
    # in one call.
    chicken_response = FakeResponse({"meals": [meal("1", "Chicken Soup"), meal("2", "Chicken Stir Fry")]})
    onion_response = FakeResponse({"meals": [meal("2", "Chicken Stir Fry")]})

    with app.app_context():
        with patch("app.mealdb.requests.get", side_effect=[chicken_response, onion_response]) as mock_get:
            result = find_recipes_by_ingredients(["chicken", "onion"])

            assert len(result) == 1
            assert result[0]["idMeal"] == "2"
            assert mock_get.call_count == 2


def test_find_recipes_when_nothing_matches_at_all(app):
    empty = FakeResponse({"meals": None})

    with app.app_context():
        with patch("app.mealdb.requests.get", return_value=empty):
            assert find_recipes_by_ingredients(["kryptonite"]) == []


def test_search_by_pantry_rejects_an_empty_pantry_before_calling_the_api(app):
    with app.app_context():
        with patch("app.mealdb.requests.get") as mock_get:
            with pytest.raises(ValueError):
                search_by_pantry([])

            mock_get.assert_not_called()


def test_search_by_pantry_wraps_connection_failures_in_mealdb_error(app):
    with app.app_context():
        with patch("app.mealdb.requests.get", side_effect=requests.ConnectionError("no network")):
            with pytest.raises(MealDBError):
                search_by_pantry(["chicken"])


def test_a_non_200_response_turns_into_mealdb_error(app):
    with app.app_context():
        with patch("app.mealdb.requests.get", return_value=FakeResponse(status_code=500)):
            with pytest.raises(MealDBError):
                find_recipes_by_ingredients(["chicken"])


def test_garbage_json_also_turns_into_mealdb_error(app):
    with app.app_context():
        with patch("app.mealdb.requests.get", return_value=FakeResponse(bad_json=True)):
            with pytest.raises(MealDBError):
                find_recipes_by_ingredients(["chicken"])


# get_recipe_details

def test_get_recipe_details_returns_the_meal_dict(app):
    response = FakeResponse({"meals": [meal("52772", "Teriyaki Chicken")]})

    with app.app_context():
        with patch("app.mealdb.requests.get", return_value=response):
            recipe = get_recipe_details("52772")

    assert recipe["strMeal"] == "Teriyaki Chicken"


def test_get_recipe_details_returns_none_for_an_unknown_id(app):
    response = FakeResponse({"meals": None})

    with app.app_context():
        with patch("app.mealdb.requests.get", return_value=response):
            assert get_recipe_details("0") is None


# extract_ingredients

def test_extract_ingredients_only_keeps_the_filled_in_slots():
    recipe = {
        "strIngredient1": "Chicken",
        "strMeasure1": "500g",
        "strIngredient2": "",
        "strMeasure2": "",
        "strIngredient3": "Soy Sauce",
        "strMeasure3": "2 tbsp",
    }
    # fill the rest of the 20 slots with empty strings like the real API does
    for i in range(4, 21):
        recipe[f"strIngredient{i}"] = ""
        recipe[f"strMeasure{i}"] = ""

    result = extract_ingredients(recipe)

    assert result == [("Chicken", "500g"), ("Soy Sauce", "2 tbsp")]


def test_extract_ingredients_handles_missing_keys_without_blowing_up():
    assert extract_ingredients({}) == []


# ingredient autocomplete

def test_list_all_ingredients_only_hits_the_api_once(app):
    response = FakeResponse({"meals": [{"strIngredient": "Chicken"}, {"strIngredient": "Beef"}]})

    with app.app_context():
        with patch("app.mealdb.requests.get", return_value=response) as mock_get:
            first_call = list_all_ingredients()
            second_call = list_all_ingredients()

            assert first_call == ["Beef", "Chicken"]
            assert second_call == first_call
            mock_get.assert_called_once()


def test_search_ingredient_names_is_case_insensitive(app):
    response = FakeResponse({"meals": [{"strIngredient": "Chicken Breast"}, {"strIngredient": "Beef"}]})

    with app.app_context():
        with patch("app.mealdb.requests.get", return_value=response):
            assert search_ingredient_names("CHICK") == ["Chicken Breast"]


def test_search_ingredient_names_with_blank_query_returns_nothing(app):
    with app.app_context():
        with patch("app.mealdb.requests.get") as mock_get:
            assert search_ingredient_names("") == []
            mock_get.assert_not_called()


def test_search_ingredient_names_respects_the_limit(app):
    names = [{"strIngredient": f"Chicken {i}"} for i in range(15)]

    with app.app_context():
        with patch("app.mealdb.requests.get", return_value=FakeResponse({"meals": names})):
            matches = search_ingredient_names("chicken", limit=3)

            assert len(matches) == 3
