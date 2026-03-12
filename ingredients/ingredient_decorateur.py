from boissons.boisson import Boisson

class IngredientDecorateur(Boisson):

    def __init__(self, boisson):
        self.boisson = boisson
