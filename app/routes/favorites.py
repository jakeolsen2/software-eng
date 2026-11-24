from flask import Blueprint, jsonify, request

from app.models import FavoriteRecipe

favorites_bp = Blueprint("favorites_api", __name__, url_prefix="/api/favorites")


@favorites_bp.route("", methods=["GET"])
def list_favorites():
    favorites = FavoriteRecipe.all()
    return jsonify([favorite.to_dict() for favorite in favorites])


@favorites_bp.route("", methods=["POST"])
def add_favorite():
    data = request.get_json(silent=True) or {}
    recipe_id = data.get("recipe_id")
    title = data.get("title")
    image_url = data.get("image_url")

    if not recipe_id or not title:
        return jsonify(error="Both 'recipe_id' and 'title' are required."), 400

    favorite, created = FavoriteRecipe.add(
        recipe_id=recipe_id, title=title, image_url=image_url
    )
    return jsonify(favorite.to_dict()), 201 if created else 200


@favorites_bp.route("/<int:favorite_id>", methods=["DELETE"])
def delete_favorite(favorite_id):
    deleted = FavoriteRecipe.delete(favorite_id)
    if not deleted:
        return jsonify(error=f"No favorite with id {favorite_id}."), 404
    return "", 204
