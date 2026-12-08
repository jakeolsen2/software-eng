"""PantryItem: an ingredient the user currently has on hand."""

from app.extensions import db
from app.models.exceptions import PantryFullError


class PantryItem(db.Model):
    __tablename__ = "pantry_items"

    MAX_ITEMS = 5

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
        }

    @classmethod
    def all(cls):
        return cls.query.all()

    @classmethod
    def add(cls, name):
        name = name.strip()

        existing = cls.query.filter_by(name=name).first()
        if existing is not None:
            return existing, False

        if cls.query.count() >= cls.MAX_ITEMS:
            raise PantryFullError(
                f"You can only have up to {cls.MAX_ITEMS} ingredients. "
                "Remove one before adding another."
            )

        item = cls(name=name)
        db.session.add(item)
        db.session.commit()
        return item, True

    @classmethod
    def delete(cls, item_id):
        item = db.session.get(cls, item_id)
        if item is None:
            return False
        db.session.delete(item)
        db.session.commit()
        return True

    @classmethod
    def ingredient_names(cls):
        """Names of everything currently in the pantry, for searching recipes."""
        return [item.name for item in cls.all()]
