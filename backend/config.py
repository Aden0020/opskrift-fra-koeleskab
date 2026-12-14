import os


class Config:
    """Samler al konfiguration ét sted, så den ikke er spredt ud i koden."""

    DATABASE_PATH = os.environ.get("DATABASE_PATH", "favorites.db")
    # 5000 er macOS' AirPlay-modtagers standardport og kolliderer ofte med Flask.
    PORT = int(os.environ.get("FLASK_PORT", 5050))
    # 127.0.0.1 lokalt; Docker sætter denne til 0.0.0.0 så containeren kan nås udefra.
    HOST = os.environ.get("FLASK_HOST", "127.0.0.1")
    # Debug-mode slår Werkzeugs fejlfindingskonsol til, som kan køre kode — kun til lokal udvikling.
    DEBUG = os.environ.get("FLASK_DEBUG", "true").lower() == "true"
