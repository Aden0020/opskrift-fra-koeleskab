import json
from typing import Optional

import requests

from backend.config import Config
from backend.models.ingredient import Ingredient
from backend.models.recipe import Recipe


class RecipeServiceError(Exception):
    """Kastes når noget går galt med at hente eller forstå opskrifter."""


class RecipeService:
    """Bindeled mellem controller og Mistral API. Al AI-logik samlet ét sted."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or Config.MISTRAL_API_KEY

    def suggest_recipes(self, raw_ingredients: list[str], count: int = 3) -> list[Recipe]:
        ingredients = [Ingredient(name) for name in raw_ingredients if name.strip()]

        if not ingredients:
            raise RecipeServiceError("Du skal angive mindst én ingrediens.")

        prompt = self._build_prompt(ingredients, count)
        response_text = self._call_mistral(prompt)
        return self._parse_recipes(response_text)

    @staticmethod
    def _build_prompt(ingredients: list[Ingredient], count: int) -> str:
        ingredient_list = ", ".join(ingredient.name for ingredient in ingredients)
        return (
            f"Jeg har følgende ingredienser derhjemme: {ingredient_list}. "
            f"Foreslå {count} opskrifter jeg kan lave, helst hvor jeg bruger flest "
            "af ingredienserne. Svar KUN med gyldig JSON, ingen forklaring udenom, "
            "i præcis dette format: "
            '{"recipes": [{"title": "...", "instructions": ["trin 1", "trin 2"], '
            '"ingredients_used": ["..."], "ingredients_missing": ["..."]}]}'
        )

    def _call_mistral(self, prompt: str) -> str:
        if not self.api_key:
            raise RecipeServiceError("Mangler MISTRAL_API_KEY i miljøvariabler.")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": Config.MISTRAL_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7,
        }

        try:
            response = requests.post(Config.MISTRAL_API_URL, headers=headers, json=payload, timeout=20)
            response.raise_for_status()
        except requests.RequestException as error:
            raise RecipeServiceError(f"Kunne ikke kontakte Mistral API: {error}") from error

        data = response.json()
        return data["choices"][0]["message"]["content"]

    @staticmethod
    def _parse_recipes(response_text: str) -> list[Recipe]:
        try:
            data = json.loads(response_text)
        except json.JSONDecodeError as error:
            raise RecipeServiceError("Kunne ikke læse svaret fra AI'en som JSON.") from error

        recipe_entries = data.get("recipes", [])
        return [Recipe.from_dict(entry) for entry in recipe_entries]
