from commandes.commande import Commande

class CommandeSurPlace(Commande):

    def afficher(self):
        print("Commande sur place")
        super().afficher()
