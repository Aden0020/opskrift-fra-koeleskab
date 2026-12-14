from backend.models.recipe import Recipe


def test_to_dict_and_from_dict_roundtrip():
    recipe = Recipe(
        recipe_id=1,
        title="Pandekager",
        instructions=["Bland ingredienserne", "Steg pandekagerne"],
        ingredients_used=["mel", "mælk", "æg"],
        ingredients_missing=["sukker"],
    )

    data = recipe.to_dict()
    rebuilt = Recipe.from_dict(data)

    assert rebuilt.id == recipe.id
    assert rebuilt.title == recipe.title
    assert rebuilt.instructions == recipe.instructions


def test_from_dict_uses_defaults_for_missing_fields():
    recipe = Recipe.from_dict({"title": "Simpel ret"})

    assert recipe.instructions == []
    assert recipe.ingredients_used == []
    assert recipe.ingredients_missing == []
