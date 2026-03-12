from boissons.cafe import Cafe
from boissons.the import The

from ingredients.lait import Lait
from ingredients.sucre import Sucre
from ingredients.caramel import Caramel

from clients.client import Client

from commandes.commande_fidele import CommandeFidele


client = Client("Ali", 1)

cafe = Cafe()
cafe = Lait(cafe)
cafe = Sucre(cafe)

the = The()
the = Caramel(the)

boisson_combo = cafe + the

commande = CommandeFidele(client)

commande.ajouter_boisson(boisson_combo)

commande.afficher()

commande.valider()

print("Points fidélité :", client.points)
