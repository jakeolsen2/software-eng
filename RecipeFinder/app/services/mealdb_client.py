"""Low-level HTTP client for TheMealDB.

This is the only place in the app that calls `requests` against
TheMealDB. It knows nothing about recipes or ingredients as domain
concepts, only how to build a URL, make a GET request, and turn any
transport-level failure into a MealDBError.
"""

import requests
from flask import current_app

from app.services.exceptions import MealDBError


class MealDBClient:
    """Thin wrapper around TheMealDB's JSON endpoints."""

    def get(self, path, params=None):
        base_url = current_app.config["MEALDB_BASE_URL"]
        api_key = current_app.config["MEALDB_API_KEY"]
        url = f"{base_url}/{api_key}/{path}"

        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except (requests.RequestException, ValueError) as exc:
            raise MealDBError(f"Failed to reach TheMealDB API: {exc}") from exc
