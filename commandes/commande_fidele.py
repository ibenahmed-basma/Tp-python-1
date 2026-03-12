from commandes.commande import Commande
from commandes.fidelite import Fidelite

class CommandeFidele(Commande, Fidelite):

    def valider(self):
        total = self.prix_total()
        self.ajouter_points(self.client, total)
        return total
