from .entree import Entree


class Evenement(Entree):

    def __init__(self, nom, description, date_evenement):
        super().__init__()

        self.nom = nom
        self.description = description
        self.date_evenement = date_evenement

    def __str__(self):
        return f"Événement : {self.nom} - {self.description}"