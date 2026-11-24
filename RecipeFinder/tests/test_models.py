import pytest

from app.models import FavoriteRecipe, PantryFullError, PantryItem


# PantryItem

def test_add_creates_a_new_item(app):
    with app.app_context():
        item, created = PantryItem.add("Onion")

        assert created is True
        assert item.name == "Onion"
        assert PantryItem.query.count() == 1


def test_add_trims_whitespace_off_the_name(app):
    with app.app_context():
        item, _ = PantryItem.add("  Carrot  ")

        assert item.name == "Carrot"


def test_adding_the_same_ingredient_twice_does_not_duplicate_it(app):
    with app.app_context():
        PantryItem.add("Garlic")
        item, created = PantryItem.add("Garlic")

        assert created is False
        assert PantryItem.query.count() == 1
        assert item.name == "Garlic"


def test_cant_add_a_sixth_ingredient(app):
    with app.app_context():
        for name in ["Chicken", "Rice", "Onion", "Garlic", "Basil"]:
            PantryItem.add(name)

        with pytest.raises(PantryFullError):
            PantryItem.add("Tomato")

        # the rejected ingredient shouldn't have snuck into the table
        assert PantryItem.query.count() == 5


def test_delete_removes_the_item(app):
    with app.app_context():
        item, _ = PantryItem.add("Basil")

        assert PantryItem.delete(item.id) is True
        assert PantryItem.query.count() == 0


def test_delete_on_an_id_that_doesnt_exist_just_returns_false(app):
    with app.app_context():
        assert PantryItem.delete(12345) is False


def test_ingredient_names_lists_everything_currently_in_the_pantry(app):
    with app.app_context():
        PantryItem.add("Flour")
        PantryItem.add("Sugar")

        names = PantryItem.ingredient_names()

        assert sorted(names) == ["Flour", "Sugar"]


def test_ingredient_names_is_empty_when_pantry_is_empty(app):
    with app.app_context():
        assert PantryItem.ingredient_names() == []


def test_pantry_item_to_dict(app):
    with app.app_context():
        item, _ = PantryItem.add("Eggs")

        assert item.to_dict() == {"id": item.id, "name": "Eggs"}


# FavoriteRecipe

def test_favorite_add_creates_a_row(app):
    with app.app_context():
        favorite, created = FavoriteRecipe.add("52772", "Teriyaki Chicken", "http://img/x.jpg")

        assert created is True
        assert favorite.recipe_id == "52772"
        assert favorite.title == "Teriyaki Chicken"
        assert favorite.image_url == "http://img/x.jpg"


def test_favorite_add_without_an_image_still_works(app):
    with app.app_context():
        favorite, created = FavoriteRecipe.add("1", "Mystery Dish")

        assert created is True
        assert favorite.image_url is None


def test_favoriting_the_same_recipe_twice_doesnt_duplicate_it(app):
    with app.app_context():
        FavoriteRecipe.add("52772", "Teriyaki Chicken", "http://img/x.jpg")
        favorite, created = FavoriteRecipe.add("52772", "Teriyaki Chicken", "http://img/x.jpg")

        assert created is False
        assert FavoriteRecipe.query.count() == 1
        assert favorite.recipe_id == "52772"


def test_favorite_delete_removes_the_row(app):
    with app.app_context():
        favorite, _ = FavoriteRecipe.add("1", "Dish")

        assert FavoriteRecipe.delete(favorite.id) is True
        assert FavoriteRecipe.query.count() == 0


def test_favorite_delete_missing_id_returns_false(app):
    with app.app_context():
        assert FavoriteRecipe.delete(999) is False


def test_is_favorite_before_and_after_saving(app):
    with app.app_context():
        assert FavoriteRecipe.is_favorite("1") is False

        FavoriteRecipe.add("1", "Dish")

        assert FavoriteRecipe.is_favorite("1") is True


def test_favorite_to_dict(app):
    with app.app_context():
        favorite, _ = FavoriteRecipe.add("1", "Dish", "http://img")

        assert favorite.to_dict() == {
            "id": favorite.id,
            "recipe_id": "1",
            "title": "Dish",
            "image_url": "http://img",
        }
