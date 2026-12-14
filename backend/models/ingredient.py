class Ingredient:
    """Repræsenterer én ingrediens. Navnet normaliseres, så 'Æg' og 'æg ' er ens."""

    def __init__(self, name: str):
        self.name = name.strip().lower()

    def __eq__(self, other):
        return isinstance(other, Ingredient) and self.name == other.name

    def __repr__(self):
        return f"Ingredient({self.name!r})"
