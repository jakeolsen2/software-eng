"""Pantry management: adding/removing ingredients, plus the ingredient
autocomplete endpoint used by the add-ingredient form."""

from flask import flash, jsonify, redirect, request, url_for

from app.models import PantryFullError, PantryItem
from app.routes import pages_bp
from app.services import MealDBError, search_ingredient_names


@pages_bp.route("/ingredients/suggestions")
def ingredient_suggestions():
    query = request.args.get("q", "")
    try:
        matches = search_ingredient_names(query)
    except MealDBError:
        matches = []
    return jsonify(suggestions=matches)


@pages_bp.route("/pantry", methods=["POST"])
def add_pantry_item():
    name = request.form.get("name", "").strip()

    if not name:
        flash("Enter an ingredient name.", "error")
    else:
        try:
            _, created = PantryItem.add(name=name)
        except PantryFullError as exc:
            flash(str(exc), "error")
        else:
            if created:
                flash(f"Added {name}.", "success")
            else:
                flash(f"{name} is already in your list.", "info")

    return redirect(url_for("pages.search_page"))


@pages_bp.route("/pantry/<int:item_id>/delete", methods=["POST"])
def delete_pantry_item(item_id):
    if PantryItem.delete(item_id):
        flash("Ingredient removed.", "success")
    else:
        flash("That ingredient was already removed.", "warning")

    return redirect(url_for("pages.search_page"))
