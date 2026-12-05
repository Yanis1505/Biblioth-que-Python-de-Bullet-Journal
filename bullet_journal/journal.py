from .entree import Entree


class Journal:
    def __init__(self):
        self.entrees = []

    def ajouter_entree(self, entree):
        if not isinstance(entree, Entree):
            raise TypeError("L'entrée doit être un objet de type Entree")

        self.entrees.append(entree)

    def lister_entrees(self):
        return self.entrees