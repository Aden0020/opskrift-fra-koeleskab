import json

import pytest

from backend.services.recipe_service import RecipeService, RecipeServiceError


class FakeResponse:
    def __init__(self, payload, status_code=200):
        self._payload = payload
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError("HTTP fejl")

    def json(self):
        return self._payload


def _fake_mistral_response(content: str) -> FakeResponse:
    return FakeResponse({"choices": [{"message": {"content": content}}]})


def test_suggest_recipes_raises_without_ingredients():
    service = RecipeService(api_key="dummy")

    with pytest.raises(RecipeServiceError):
        service.suggest_recipes([])


def test_suggest_recipes_raises_without_api_key():
    service = RecipeService(api_key="")

    with pytest.raises(RecipeServiceError):
        service.suggest_recipes(["æg"])


def test_suggest_recipes_parses_valid_response(monkeypatch):
    service = RecipeService(api_key="dummy-key")
    valid_json = json.dumps(
        {
            "recipes": [
                {
                    "title": "Æggekage",
                    "instructions": ["Pisk æggene", "Steg på panden"],
                    "ingredients_used": ["æg"],
                    "ingredients_missing": ["bacon"],
                }
            ]
        }
    )

    monkeypatch.setattr(
        "backend.services.recipe_service.requests.post",
        lambda *args, **kwargs: _fake_mistral_response(valid_json),
    )

    recipes = service.suggest_recipes(["æg"])

    assert len(recipes) == 1
    assert recipes[0].title == "Æggekage"


def test_suggest_recipes_raises_on_invalid_json(monkeypatch):
    service = RecipeService(api_key="dummy-key")

    monkeypatch.setattr(
        "backend.services.recipe_service.requests.post",
        lambda *args, **kwargs: _fake_mistral_response("ikke json"),
    )

    with pytest.raises(RecipeServiceError):
        service.suggest_recipes(["æg"])
