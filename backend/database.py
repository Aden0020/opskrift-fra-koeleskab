import sqlite3

from backend.config import Config


def get_connection():
    """Opretter en ny forbindelse til SQLite-databasen for hvert kald."""
    connection = sqlite3.connect(Config.DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_database():
    """Opretter favorites-tabellen, hvis den ikke findes i forvejen."""
    connection = get_connection()
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            instructions TEXT NOT NULL,
            ingredients_used TEXT NOT NULL,
            ingredients_missing TEXT NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()
