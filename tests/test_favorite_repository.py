import pytest

from backend.config import Config
from backend.database import init_database
from backend.models.favorite_repository import FavoriteRepository
from backend.models.recipe import Recipe


@pytest.fixture
def repository(tmp_path, monkeypatch):
    monkeypatch.setattr(Config, "DATABASE_PATH", str(tmp_path / "test_favorites.db"))
    init_database()
    return FavoriteRepository()


def _make_recipe(title):
    return Recipe(title=title, instructions=["Trin 1"], ingredients_used=["æg"], ingredients_missing=[])


def test_save_assigns_id(repository):
    saved = repository.save(_make_recipe("Suppe"))

    assert saved.id is not None


def test_get_all_returns_newest_first(repository):
    repository.save(_make_recipe("Suppe"))
    repository.save(_make_recipe("Salat"))

    favorites = repository.get_all()

    assert [favorite.title for favorite in favorites] == ["Salat", "Suppe"]


def test_delete_removes_recipe(repository):
    saved = repository.save(_make_recipe("Suppe"))

    repository.delete(saved.id)

    assert repository.get_all() == []
