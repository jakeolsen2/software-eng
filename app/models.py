from app.extensions import db


class PantryItem(db.Model):
    __tablename__ = "pantry_items"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    quantity = db.Column(db.String(50), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "quantity": self.quantity,
        }

    @classmethod
    def all(cls):
        return cls.query.all()

    @classmethod
    def add(cls, name, quantity):
        item = cls(name=name, quantity=quantity)
        db.session.add(item)
        db.session.commit()
        return item

    @classmethod
    def delete(cls, item_id):
        item = cls.query.get(item_id)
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
        favorite = cls.query.get(favorite_id)
        if favorite is None:
            return False
        db.session.delete(favorite)
        db.session.commit()
        return True
