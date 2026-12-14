import os


class Config:
    """Samler al konfiguration ét sted, så den ikke er spredt ud i koden."""

    DATABASE_PATH = os.environ.get("DATABASE_PATH", "favorites.db")
    # 5000 er macOS' AirPlay-modtagers standardport og kolliderer ofte med Flask.
    PORT = int(os.environ.get("FLASK_PORT", 5050))
