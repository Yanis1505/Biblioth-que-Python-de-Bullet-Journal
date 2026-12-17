"""Les notes du journal : des idées ou des informations à retenir."""

from .entree import Entree


class Note(Entree):
    """Un simple texte à retenir, avec une description facultative.

    Une note n'a besoin de rien de plus qu'une Entree : elle reprend donc
    telle quelle sa création, Note(nom, description="", date_log=None).
    """

    @property
    def symbole(self) -> str:
        """Renvoie le symbole associé à une note."""
        return "–"

    def ligne(self) -> str:
        """Renvoie la ligne de la note avec son signifiant."""
        prefixe = f"{self.signifiant.value} " if self.signifiant else ""
        return f"{prefixe}{self.symbole} {self.nom}"

    def __str__(self) -> str:
        """Renvoie le texte à afficher, avec la description si elle existe."""
        if self.description:
            return f"Note : {self.nom} - {self.description}"
        return f"Note : {self.nom}"
