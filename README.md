# Bibliothèque Python de Bullet Journal

Projet de groupe de Yanis, Adam et Naïm.

Un bullet journal est un carnet où l'on note ses tâches, ses événements et ses idées. Notre but est d'en faire une version en Python. Pour l'instant, tout reste en mémoire : quand le programme s'arrête, rien n'est sauvegardé.

On code chacun notre tour. Avant de commencer, lis la dernière entrée du [journal de bord](#journal-de-bord). Quand tu as fini, ajoutes-en une.

## Ce qui existe déjà

Une **classe** est un modèle qui sert à créer des objets. Par exemple, la classe `Tache` permet de créer autant de tâches qu'on veut.

| Fichier | Classe | Rôle |
| --- | --- | --- |
| `bullet_journal/entree.py` | `Entree` | La base commune : donne à chaque entrée un identifiant unique et une date de création. |
| `bullet_journal/tache.py` | `Tache` | Une chose à faire. On peut la terminer ou l'abandonner. |
| `bullet_journal/evenement.py` | `Evenement` | Quelque chose de prévu à une date, comme une réunion. |
| `bullet_journal/note.py` | `Note` | Un simple texte à retenir. |
| `bullet_journal/journal.py` | `Journal` | Le carnet : on y ajoute des entrées et on peut les lister. |
| `bullet_journal/exceptions.py` | aucune | Vide. Contiendra nos propres erreurs. |
| `bullet_journal/__init__.py` | aucune | Vide, c'est normal : il indique à Python que le dossier est un paquet, c'est-à-dire un dossier de code qu'on peut importer. |
| `main.py` | aucune | Une démonstration qui crée des entrées et les affiche. |
| `tests/` | aucune | Le dossier de nos futurs tests. |
| `requirements.txt` | aucune | La liste des outils à installer. |

`Tache`, `Evenement` et `Note` **héritent** de `Entree` : elles récupèrent automatiquement son identifiant et sa date de création, sans recopier le code.

## Lancer le projet

Il faut Python 3.11 ou plus récent. Toutes les commandes se tapent dans un terminal ouvert dans le dossier du projet.

### 1. Installer les outils (une seule fois)

Sur Windows (PowerShell) :

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Sur Mac :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

La première ligne crée un **environnement virtuel** : un dossier `.venv` qui contient les outils de ce projet, séparés du reste de l'ordinateur. La deuxième l'active. La troisième installe les outils.

À chaque nouveau terminal, refais seulement la deuxième ligne. Si `(.venv)` s'affiche au début de la ligne, c'est bon.

Si Windows refuse d'activer l'environnement (message rouge), tape cette commande, puis réessaie. Elle ne vaut que pour le terminal ouvert :

```powershell
Set-ExecutionPolicy -Scope Process RemoteSigned
```

### 2. Lancer la démonstration

```bash
python main.py
```

### 3. Lancer les tests et les vérifications

```bash
python -m pytest
python -m flake8 bullet_journal tests main.py
python -m pydocstyle bullet_journal main.py
```

- **pytest** lance nos tests. Pour l'instant, il affiche `no tests ran` : c'est normal, on n'en a pas encore écrit.
- **flake8** vérifie que le code est bien présenté (espaces, lignes vides...).
- **pydocstyle** vérifie les **docstrings**, les petits textes qui expliquent à quoi sert une classe ou une fonction.

Si flake8 et pydocstyle n'affichent rien, tout est bon. Aujourd'hui, ils signalent des choses à corriger : le code marche quand même.

## Journal de bord

La séance la plus récente est en bas.

### 5 décembre – Adam

**Ce qui a été ajouté**

- **La structure du projet** : le dossier `bullet_journal` pour le code, `tests` pour les tests, et `.gitignore`, qui liste les fichiers à ne pas envoyer sur GitHub.
- **`Entree`** : la base commune à tout ce qu'on écrit dans le journal.
- **`Tache`, `Evenement` et `Note`** : les trois sortes d'entrées. Une tâche a un statut : `active`, `terminee` ou `abandonnee`.
- **`Journal`** : le carnet qui range les entrées dans une liste. Si on essaie d'y ajouter autre chose qu'une entrée, il affiche une erreur.
- **`main.py`** : une démonstration qui crée une tâche, un événement et une note, puis les ajoute au journal et les affiche.

**À quoi ça sert**

C'est le cœur du projet : on peut déjà créer des entrées et les ranger dans un journal.

**Ce qui reste vide ou à faire**

- `exceptions.py` est vide.
- Le dossier `tests` ne contient aucun test. Pour l'instant, on vérifie le résultat à l'œil avec `main.py`.

**Prochaine étape** : installer les outils pour tester et vérifier le code.

### 12 décembre – Yanis

**Ce qui a été ajouté**

- **`requirements.txt`** : la liste des outils du projet, avec leur version. C'est comme une liste de courses : une seule commande installe tout, et on a tous les trois les mêmes versions.
- **Trois outils** : pytest, flake8 et pydocstyle (expliqués plus haut).
- **Ce README** : pour que chacun comprenne où en est le projet avant de reprendre.

**À quoi ça sert**

On peut maintenant vérifier notre code automatiquement, et reprendre le travail des autres plus facilement.

**Prochaine étape** pour celui qui reprend

1. Installer les outils en suivant la partie « Lancer le projet ».
2. Écrire un premier test dans `tests/test_tache.py` : créer une tâche, appeler `terminer()` et vérifier que son statut devient `terminee`.
3. Ensuite, corriger ce que signalent flake8 et pydocstyle.
