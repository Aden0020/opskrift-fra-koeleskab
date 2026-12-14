import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Samler al konfiguration ét sted, så den ikke er spredt ud i koden."""

    MISTRAL_API_KEY = os.environ.get("MISTRAL_API_KEY", "")
    MISTRAL_API_URL = "https://api.mistral.ai/v1/chat/completions"
    MISTRAL_MODEL = "mistral-small-latest"
    DATABASE_PATH = os.environ.get("DATABASE_PATH", "favorites.db")
