import os


class Config:
    """Samler al konfiguration ét sted, så den ikke er spredt ud i koden."""

    DATABASE_PATH = os.environ.get("DATABASE_PATH", "favorites.db")
