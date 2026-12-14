from flask import Blueprint, jsonify, request

from backend.models.favorite_repository import FavoriteRepository
from backend.models.recipe import Recipe

favorite_blueprint = Blueprint("favorites", __name__, url_prefix="/api/favorites")
favorite_repository = FavoriteRepository()


@favorite_blueprint.route("", methods=["GET"])
def get_favorites():
    favorites = favorite_repository.get_all()
    return jsonify({"favorites": [favorite.to_dict() for favorite in favorites]})


@favorite_blueprint.route("", methods=["POST"])
def add_favorite():
    payload = request.get_json(silent=True) or {}

    if not payload.get("title"):
        return jsonify({"error": "Opskriften mangler en titel."}), 400

    recipe = Recipe.from_dict(payload)
    saved_recipe = favorite_repository.save(recipe)
    return jsonify(saved_recipe.to_dict()), 201


@favorite_blueprint.route("/<int:recipe_id>", methods=["DELETE"])
def delete_favorite(recipe_id):
    favorite_repository.delete(recipe_id)
    return "", 204
