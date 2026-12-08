"""Error types for the model layer."""


class PantryFullError(Exception):
    """Raised when trying to add more than PantryItem.MAX_ITEMS ingredients."""
