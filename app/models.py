from app.extensions import db


class PantryFullError(Exception):
    """Raised when trying to add more than PantryItem.MAX_ITEMS ingredients."""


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


class FavoriteRecipe(db.Model):
    __tablename__ = "favorite_recipes"

    id = db.Column(db.Integer, primary_key=True)
    recipe_id = db.Column(db.String(50), nullable=False, unique=True)
    title = db.Column(db.String(200), nullable=False)
    image_url = db.Column(db.String(300))

    def to_dict(self):
        return {
            "id": self.id,
            "recipe_id": self.recipe_id,
            "title": self.title,
            "image_url": self.image_url,
        }

    @classmethod
    def all(cls):
        return cls.query.all()

    @classmethod
    def add(cls, recipe_id, title, image_url=None):
        existing = cls.query.filter_by(recipe_id=recipe_id).first()
        if existing is not None:
            return existing, False

        favorite = cls(recipe_id=recipe_id, title=title, image_url=image_url)
        db.session.add(favorite)
        db.session.commit()
        return favorite, True

    @classmethod
    def delete(cls, favorite_id):
        favorite = db.session.get(cls, favorite_id)
        if favorite is None:
            return False
        db.session.delete(favorite)
        db.session.commit()
        return True

    @classmethod
    def is_favorite(cls, recipe_id):
        return cls.query.filter_by(recipe_id=recipe_id).first() is not None
