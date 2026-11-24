from flask import Blueprint, jsonify, request

from app.models import PantryItem

pantry_bp = Blueprint("pantry_api", __name__, url_prefix="/api/pantry")


@pantry_bp.route("", methods=["GET"])
def list_pantry():
    items = PantryItem.all()
    return jsonify([item.to_dict() for item in items])


@pantry_bp.route("", methods=["POST"])
def add_pantry_item():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    quantity = data.get("quantity")

    if not name or not quantity:
        return jsonify(error="Both 'name' and 'quantity' are required."), 400

    item = PantryItem.add(name=name, quantity=quantity)
    return jsonify(item.to_dict()), 201


@pantry_bp.route("/<int:item_id>", methods=["DELETE"])
def delete_pantry_item(item_id):
    deleted = PantryItem.delete(item_id)
    if not deleted:
        return jsonify(error=f"No pantry item with id {item_id}."), 404
    return "", 204
