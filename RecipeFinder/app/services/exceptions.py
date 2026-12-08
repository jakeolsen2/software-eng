"""Error types for the recipe-service layer."""


class MealDBError(Exception):
    """Raised when TheMealDB API can't be reached or returns something unusable.

    Every connection failure, non-2xx response, and malformed-JSON body
    collapses to this one type, so nothing above the client layer has to
    know what a raw requests exception looks like.
    """
