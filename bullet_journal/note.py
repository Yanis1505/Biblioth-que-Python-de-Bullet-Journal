from .entree import Entree


class Note(Entree):

    def __init__(self, contenu):
        super().__init__()

        self.contenu = contenu
    def __str__(self):
        return f"Note : {self.contenu}"