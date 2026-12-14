import json

from backend.database import get_connection
from backend.models.recipe import Recipe


class FavoriteRepository:
    """Eneste klasse der kender til SQL. Resten af appen taler kun med Recipe-objekter."""

    def save(self, recipe: Recipe) -> Recipe:
        connection = get_connection()
        cursor = connection.execute(
            """
            INSERT INTO favorites (title, instructions, ingredients_used, ingredients_missing)
            VALUES (?, ?, ?, ?)
            """,
            (
                recipe.title,
                json.dumps(recipe.instructions),
                json.dumps(recipe.ingredients_used),
                json.dumps(recipe.ingredients_missing),
            ),
        )
        connection.commit()
        recipe.id = cursor.lastrowid
        connection.close()
        return recipe

    def get_all(self) -> list[Recipe]:
        connection = get_connection()
        rows = connection.execute("SELECT * FROM favorites ORDER BY id DESC").fetchall()
        connection.close()
        return [self._row_to_recipe(row) for row in rows]

    def delete(self, recipe_id: int) -> None:
        connection = get_connection()
        connection.execute("DELETE FROM favorites WHERE id = ?", (recipe_id,))
        connection.commit()
        connection.close()

    @staticmethod
    def _row_to_recipe(row) -> Recipe:
        return Recipe(
            recipe_id=row["id"],
            title=row["title"],
            instructions=json.loads(row["instructions"]),
            ingredients_used=json.loads(row["ingredients_used"]),
            ingredients_missing=json.loads(row["ingredients_missing"]),
        )
