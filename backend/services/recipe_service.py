from typing import Optional

from backend.data.recipe_catalog import RECIPE_CATALOG
from backend.models.ingredient import Ingredient
from backend.models.recipe import Recipe


class RecipeServiceError(Exception):
    """Kastes når brugerens input ikke kan bruges til at finde opskrifter."""


class RecipeService:
    """Matcher brugerens ingredienser mod et fast katalog af opskrifter.

    Kataloget sendes ind via konstruktøren (dependency injection), så det
    nemt kan skiftes ud i tests eller hvis data senere skal komme et andet
    sted fra — uden at controlleren, der bruger RecipeService, skal ændres.
    """

    def __init__(self, catalog: Optional[list] = None):
        self.catalog = catalog if catalog is not None else RECIPE_CATALOG

    def suggest_recipes(self, raw_ingredients: list, count: int = 3) -> list:
        ingredients = [Ingredient(name) for name in raw_ingredients if name.strip()]

        if not ingredients:
            raise RecipeServiceError("Du skal angive mindst én ingrediens.")

        user_ingredient_names = {ingredient.name for ingredient in ingredients}

        matches = []
        for entry in self.catalog:
            match = self._match_entry(entry, user_ingredient_names)
            if match is not None:
                matches.append(match)

        matches.sort(key=lambda recipe: len(recipe.ingredients_used), reverse=True)
        return matches[:count]

    @staticmethod
    def _match_entry(entry: dict, user_ingredient_names: set) -> Optional[Recipe]:
        recipe_ingredient_names = {Ingredient(name).name for name in entry["ingredients"]}
        used = sorted(user_ingredient_names & recipe_ingredient_names)

        if not used:
            return None

        missing = sorted(recipe_ingredient_names - user_ingredient_names)
        return Recipe(
            title=entry["title"],
            instructions=entry["instructions"],
            ingredients_used=used,
            ingredients_missing=missing,
        )
