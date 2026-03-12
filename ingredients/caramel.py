from ingredients.ingredient_decorateur import IngredientDecorateur

class Caramel(IngredientDecorateur):

    def cout(self):
        return self.boisson.cout() + 0.7

    def description(self):
        return self.boisson.description() + ", Caramel"
