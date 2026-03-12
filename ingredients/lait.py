from ingredients.ingredient_decorateur import IngredientDecorateur

class Lait(IngredientDecorateur):

    def cout(self):
        return self.boisson.cout() + 0.5

    def description(self):
        return self.boisson.description() + ", Lait"
