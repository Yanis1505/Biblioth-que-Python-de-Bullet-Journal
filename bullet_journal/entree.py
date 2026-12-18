"""La base commune à toutes les entrées du journal."""

import logging
import uuid
from abc import ABC, abstractmethod
from datetime import date, datetime
from enum import Enum

from .exceptions import DateInvalideError, NomVideError


logger = logging.getLogger(__name__)


class Signifiant(Enum):
    """Les marques facultatives associées à une entrée."""

    PRIORITE = "*"
    IDEE = "!"


def valider_date(valeur: date) -> date:
    """Renvoie la date si elle est correcte, sinon lève une erreur."""
    # Un datetime (date + heure) est aussi une date pour Python, mais on ne
    # peut pas le comparer à une date simple : on le refuse donc.
    if isinstance(valeur, datetime) or not isinstance(valeur, date):
        raise DateInvalideError(
            "La date doit être de type date, par exemple date(2026, 12, 25)"
        )
    return valeur


class Entree(ABC):
    """Modèle commun aux tâches, aux événements et aux notes.

    On ne crée jamais une Entree directement : on crée une Tache, un
    Evenement ou une Note.
    """

    def __init__(
        self,
        nom: str,
        description: str = "",
        date_log: date | None = None,
        signifiant: Signifiant | None = None,
    ) -> None:
        """Crée une entrée, rangée par défaut à la date du jour."""
        if not isinstance(nom, str) or not isinstance(description, str):
            # TypeError n'est pas une de nos erreurs : on la note nous-mêmes.
            logger.error(f"Création refusée : nom {nom!r}")
            raise TypeError("Le nom et la description doivent être du texte")
        if not nom.strip():
            raise NomVideError("Le nom ne peut pas être vide")
        if signifiant is not None and not isinstance(signifiant, Signifiant):
            raise TypeError("Le signifiant doit être de type Signifiant")

        self.id: str = str(uuid.uuid4())
        self.nom: str = nom
        self.description: str = description
        self.date_creation: datetime = datetime.now()
        self.date_log: date = (
            date.today() if date_log is None else valider_date(date_log)
        )
        self.signifiant: Signifiant | None = signifiant
        logger.debug(f"Création : {type(self).__name__} « {nom} »")

    @abstractmethod
    def __str__(self) -> str:
        """Renvoie le texte à afficher pour cette entrée."""

    @property
    @abstractmethod
    def symbole(self) -> str:
        """Renvoie le symbole du Bullet Journal pour cette entrée."""

    def ligne(self) -> str:
        """Renvoie la ligne du log : signifiant éventuel, symbole et nom.

        Chaque sorte d'entrée donne son propre symbole : la même méthode
        affiche donc • pour une tâche, ○ pour un événement, – pour une note.
        """
        return f"{self._prefixe()}{self.symbole} {self.nom}"

    def _prefixe(self) -> str:
        """Renvoie le signifiant suivi d'une espace, ou rien."""
        if self.signifiant is None:
            return ""
        return f"{self.signifiant.value} "
