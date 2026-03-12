from commandes.commande import Commande

class CommandeEmporter(Commande):

    def afficher(self):
        print("Commande à emporter")
        super().afficher()
