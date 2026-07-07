"""TaskFlow application package."""

from flask import Flask

from app.config import Config
from app.database import close_db, init_db
from app.routes import bp


def create_app(config=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    app.config.update(config or {})

    app.register_blueprint(bp)
    app.teardown_appcontext(close_db)

    with app.app_context():
        init_db()

    return app
