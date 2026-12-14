import pytest

from backend.services.recipe_service import RecipeService, RecipeServiceError

TEST_CATALOG = [
    {
        "title": "Æggekage",
        "ingredients": ["æg", "mel", "mælk"],
        "instructions": ["Pisk æg, mel og mælk", "Steg på panden"],
    },
    {
        "title": "Omelet",
        "ingredients": ["æg", "ost"],
        "instructions": ["Pisk æg", "Steg og drys med ost"],
    },
    {
        "title": "Frugtsalat",
        "ingredients": ["æble", "banan"],
        "instructions": ["Skær frugten i stykker", "Bland og server"],
    },
]


def test_suggest_recipes_raises_without_ingredients():
    service = RecipeService(catalog=TEST_CATALOG)

    with pytest.raises(RecipeServiceError):
        service.suggest_recipes([])


def test_suggest_recipes_finds_matching_recipes():
    service = RecipeService(catalog=TEST_CATALOG)

    recipes = service.suggest_recipes(["æg", "mel", "mælk"])

    titles = [recipe.title for recipe in recipes]
    assert "Æggekage" in titles
    assert "Frugtsalat" not in titles


def test_suggest_recipes_ranks_best_match_first():
    service = RecipeService(catalog=TEST_CATALOG)

    recipes = service.suggest_recipes(["æg", "mel", "mælk"])

    assert recipes[0].title == "Æggekage"
    assert len(recipes[0].ingredients_used) == 3


def test_suggest_recipes_fills_in_missing_ingredients():
    service = RecipeService(catalog=TEST_CATALOG)

    recipes = service.suggest_recipes(["æg"])
    omelet = next(recipe for recipe in recipes if recipe.title == "Omelet")

    assert omelet.ingredients_used == ["æg"]
    assert omelet.ingredients_missing == ["ost"]


def test_suggest_recipes_respects_count_limit():
    service = RecipeService(catalog=TEST_CATALOG)

    recipes = service.suggest_recipes(["æg"], count=1)

    assert len(recipes) == 1


def test_suggest_recipes_returns_empty_list_when_nothing_matches():
    service = RecipeService(catalog=TEST_CATALOG)

    recipes = service.suggest_recipes(["enhjørningestøv"])

    assert recipes == []
