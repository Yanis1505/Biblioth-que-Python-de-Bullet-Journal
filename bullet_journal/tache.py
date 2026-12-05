from .entree import Entree


class Tache(Entree):

    def __init__(self, nom, description):
        super().__init__()

        self.nom = nom
        self.description = description
        self.statut = "active"

    def terminer(self):
        self.statut = "terminee"

    def abandonner(self):
        self.statut = "abandonnee"

    def __str__(self):
        return f"Tâche : {self.nom} - {self.description} ({self.statut})"
