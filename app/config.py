import os

from dotenv import load_dotenv

# Load variables from a .env file in the project root, if present.
load_dotenv()


class Config:
    """Central place for app settings: secrets, database, and API config."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///recipe_finder.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    MEALDB_API_KEY = os.environ.get("MEALDB_API_KEY", "")
    MEALDB_BASE_URL = os.environ.get(
        "MEALDB_BASE_URL", "https://www.themealdb.com/api/json/v1"
    )
