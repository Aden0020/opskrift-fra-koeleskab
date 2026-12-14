from flask import Flask

from backend.controllers.favorite_controller import favorite_blueprint
from backend.controllers.recipe_controller import recipe_blueprint
from backend.database import init_database


def create_app() -> Flask:
    """App factory: samler alle controllere og sikrer databasen er klar."""
    app = Flask(__name__)
    init_database()
    app.register_blueprint(recipe_blueprint)
    app.register_blueprint(favorite_blueprint)
    return app
