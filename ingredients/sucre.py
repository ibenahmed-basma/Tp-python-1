from ingredients.ingredient_decorateur import IngredientDecorateur

class Sucre(IngredientDecorateur):

    def cout(self):
        return self.boisson.cout() + 0.2

    def description(self):
        return self.boisson.description() + ", Sucre"
