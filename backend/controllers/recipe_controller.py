from flask import Blueprint, jsonify, request

from backend.services.recipe_service import RecipeService, RecipeServiceError

recipe_blueprint = Blueprint("recipes", __name__, url_prefix="/api/recipes")
recipe_service = RecipeService()


@recipe_blueprint.route("/suggest", methods=["POST"])
def suggest_recipes():
    payload = request.get_json(silent=True) or {}
    ingredients = payload.get("ingredients", [])

    try:
        recipes = recipe_service.suggest_recipes(ingredients)
    except RecipeServiceError as error:
        return jsonify({"error": str(error)}), 400

    return jsonify({"recipes": [recipe.to_dict() for recipe in recipes]})
