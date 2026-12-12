# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commandes

Le projet n'utilise que la bibliothèque standard de Python : pas de dépendances, de packaging ni de linter configurés.

- Lancer le script de démonstration, depuis la racine du dépôt : `python main.py`

Il n'y a pas encore de tests automatisés : `tests/` ne contient qu'un `__init__.py` vide et aucun framework n'est déclaré. Les « tests » actuels sont les `print` de `main.py`, à vérifier à l'œil. Le `.gitignore` prévoit pytest et coverage, mais pytest n'est pas déclaré comme dépendance.

## Architecture

Le paquet `bullet_journal` modélise un bullet journal en mémoire, sans persistance.

- `Entree` (`entree.py`) est la classe de base : elle attribue à chaque entrée un `id` (UUID sous forme de chaîne) et une `date_creation`. Toute sous-classe doit appeler `super().__init__()` pour les obtenir.
- `Tache`, `Evenement` et `Note` en héritent, chacune dans son module, et définissent leur propre `__str__`. Elles n'ont pas de champ de texte commun : `Tache` et `Evenement` ont `nom` et `description`, `Note` n'a que `contenu`.
- `Journal` (`journal.py`) n'hérite pas d'`Entree` : il contient une liste d'entrées. `ajouter_entree` lève `TypeError` pour tout objet qui n'est pas une `Entree` ; un nouveau type d'entrée doit donc en hériter. `lister_entrees` renvoie la liste interne elle-même, pas une copie.

Points à connaître :

- `Tache.statut` est une chaîne sans accent : `"active"`, `"terminee"` ou `"abandonnee"`, modifiée par `terminer()` et `abandonner()`.
- `Evenement.date_evenement` est stockée telle quelle, sans validation (`main.py` passe une chaîne `"AAAA-MM-JJ"`), alors que `date_creation` est un `datetime`.
- `exceptions.py` est vide : aucune exception propre au projet n'existe encore.
- `bullet_journal/__init__.py` n'exporte rien : importer depuis les sous-modules, par exemple `from bullet_journal.tache import Tache`.

## Conventions

Le code est en français : noms de classes, méthodes et attributs sans accents (`Tache`, `ajouter_entree`), textes affichés et messages d'erreur avec accents. Les messages de commit sont aussi en français.

## Règles de travail

- Nous sommes 3 débutants en Python : explique chaque changement simplement, en français, et dis à quoi il sert dans le projet.
- Par défaut, avance par petites étapes. Si on te demande de coder une partie entière d'un coup, fais-le, puis explique ce que tu as fait.
- Respecte le sujet : PEP 8, type hints, docstrings, exceptions personnalisées, logging, tests pytest, CI GitHub Actions.
- Ne travaille jamais directement sur main : crée une branche par fonctionnalité, fais de petits commits avec des messages clairs en français, puis une pull request.
- Demande-moi toujours avant de faire un commit ou un push.
