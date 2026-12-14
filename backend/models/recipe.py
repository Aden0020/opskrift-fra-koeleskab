class Recipe:
    """Domæneobjekt for en opskrift. Kender ikke noget til database eller HTTP."""

    def __init__(self, title, instructions, ingredients_used, ingredients_missing, recipe_id=None):
        self.id = recipe_id
        self.title = title
        self.instructions = instructions
        self.ingredients_used = ingredients_used
        self.ingredients_missing = ingredients_missing

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "instructions": self.instructions,
            "ingredients_used": self.ingredients_used,
            "ingredients_missing": self.ingredients_missing,
        }

    @staticmethod
    def from_dict(data: dict) -> "Recipe":
        return Recipe(
            recipe_id=data.get("id"),
            title=data["title"],
            instructions=data.get("instructions", []),
            ingredients_used=data.get("ingredients_used", []),
            ingredients_missing=data.get("ingredients_missing", []),
        )
