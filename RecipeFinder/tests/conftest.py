import pytest

from app import create_app
from app.config import Config
from app.extensions import db
from app.services import default_provider


class TestConfig(Config):
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    TESTING = True
    SECRET_KEY = "not-a-real-secret"
    MEALDB_API_KEY = "1"
    MEALDB_BASE_URL = "https://www.themealdb.com/api/json/v1"


@pytest.fixture
def app():
    flask_app = create_app(TestConfig)

    yield flask_app

    with flask_app.app_context():
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture(autouse=True)
def _clear_ingredient_cache():
    # list_all_ingredients() caches its result on the provider, which
    # bleeds across tests if we don't reset it before each one runs.
    default_provider._ingredient_name_cache = None
    yield
    default_provider._ingredient_name_cache = None
