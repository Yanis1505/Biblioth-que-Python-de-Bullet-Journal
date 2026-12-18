# Rapport final – Bibliothèque Python de Bullet Journal

**Groupe** : Yanis, Adam et Naim
**Langage** : Python 3.11
**Réalisé** : niveau 1 (le socle) et niveau 2 (la méthode Bullet Journal)

Le [README](README.md) contient notre journal de bord complet, séance par séance. Ce rapport en est la synthèse.

## Sommaire

1. [Le projet](#1-le-projet)
2. [Notre plan de départ](#2-notre-plan-de-départ)
3. [Ce que fait la bibliothèque](#3-ce-que-fait-la-bibliothèque)
4. [Captures d'écran](#4-captures-décran)
5. [Comment le code est construit](#5-comment-le-code-est-construit)
6. [Comment on s'est organisés](#6-comment-on-sest-organisés)
7. [Nos choix techniques](#7-nos-choix-techniques)
8. [Qualité du code](#8-qualité-du-code)
9. [Difficultés rencontrées](#9-difficultés-rencontrées)
10. [Installer et utiliser](#10-installer-et-utiliser)
11. [Bilan](#11-bilan)

---

## 1. Le projet

Un **Bullet Journal** est une méthode d'organisation sur papier, créée par Ryder Carroll. On y note, jour après jour, des entrées courtes : des **tâches** (•), des **événements** (○) et des **notes** (–). En fin de journée ou de mois, chaque tâche pas terminée est **migrée** (reportée), **planifiée** (prévue pour plus tard) ou **abandonnée**.

Notre objectif : écrire une **bibliothèque Python** qui gère ce journal, réutilisable par d'autres programmes (en ligne de commande, web ou mobile). Le projet met en pratique la programmation orientée objet, les exceptions personnalisées, les logs, les tests avec pytest, le respect de PEP 8 et l'intégration continue avec GitHub Actions.

---

## 2. Notre plan de départ

### Le découpage du sujet

Le sujet est divisé en niveaux. On a d'abord visé un niveau 1 complet, testé et documenté, puis le niveau 2. Chaque bloc ci-dessous est devenu une ou plusieurs branches Git.

```mermaid
flowchart LR
    S([Sujet : bibliothèque<br>Bullet Journal]) --> N1[Niveau 1 : le socle]
    S --> N2[Niveau 2 : la méthode<br>Bullet Journal]

    N1 --> E[Modèle des entrées<br>Tâche, Événement, Note]
    N1 --> J[Le journal<br>ajouter, supprimer, lister]
    N1 --> X[Erreurs<br>personnalisées]
    N1 --> L[Logs]
    N1 --> T[Tests + CI]
    N1 --> D[Documentation]

    N2 --> A[A. Signifiants<br>et symboles]
    N2 --> B[B. Daily Log<br>et Monthly Log]
    N2 --> C[C. Migration de<br>toutes les tâches]
    N2 --> AF[Affichage d'un log<br>avec les symboles]
```

### Le modèle objet prévu

Avant d'écrire les classes, la structure du projet a été créée avec un fichier par classe, en suivant le vocabulaire du sujet : une classe de base commune, trois sortes d'entrées qui en héritent, et un journal qui les contient.

```mermaid
classDiagram
    direction LR
    class Entree {
        <<abstraite>>
        identifiant unique
        nom, description
        date de création
        date du log
    }
    class Tache {
        statut
    }
    class Evenement {
        date, heure
    }
    class Note
    class Journal {
        entrées
    }
    Entree <|-- Tache
    Entree <|-- Evenement
    Entree <|-- Note
    Journal o-- Entree : contient
```

### La structure des dossiers

```text
Bullet-Journal/
├── bullet_journal/          # la bibliothèque
│   ├── entree.py            # la base commune à toutes les entrées
│   ├── tache.py             # les tâches et leurs statuts
│   ├── evenement.py         # les événements
│   ├── note.py              # les notes
│   ├── journal.py           # le journal : ranger, retrouver, afficher, migrer
│   ├── exceptions.py        # nos erreurs personnalisées
│   └── logs.py              # la configuration des fichiers de logs
├── tests/                   # un fichier de tests par partie
├── logs/                    # debug.log et erreurs.log
├── .github/workflows/ci.yml # la vérification automatique sur GitHub
├── main.py                  # la démonstration
├── requirements.txt         # les outils à installer
├── README.md                # le journal de bord
└── RAPPORT_FINAL.md         # ce rapport
```

### Nos règles de travail

Fixées au lancement du travail en groupe et écrites dans le README pour que chacun les suive :

1. **Une partie = une branche = une Pull Request.** On ne travaille jamais directement sur `main`.
2. **Avant chaque envoi**, on lance les tests et les vérifications : tout doit passer.
3. **GitHub vérifie tout seul** chaque envoi (la CI). On ne fusionne que si la coche est verte.
4. **Chaque séance est racontée** dans le journal de bord du README, avec une « prochaine étape » pour celui qui reprend.
5. **Un seul style** : noms en français, types et docstrings partout.

```mermaid
flowchart LR
    A[Partir de la dernière<br>version de main] --> B[Créer une branche]
    B --> C[Coder + écrire<br>les tests]
    C --> D{Tests et<br>vérifications OK ?}
    D -- non --> C
    D -- oui --> E[Commit + push]
    E --> F[Pull Request]
    F --> G{CI verte ?}
    G -- non --> C
    G -- oui --> H[Fusion dans main]
    H --> I[Les autres récupèrent<br>main avec git pull]
```

---

## 3. Ce que fait la bibliothèque

### Niveau 1 : le socle

- ✅ **Créer des tâches, des événements et des notes**, avec un identifiant unique, un nom, une description et une date.
- ✅ **Gérer la vie d'une tâche** : à faire, terminée, migrée, planifiée, abandonnée.
- ✅ **Supprimer une entrée** et **lister les tâches en cours**.
- ✅ **Des événements avec une date** et une heure facultative.
- ✅ **Des erreurs claires** : nom vide, date invalide, entrée introuvable, changement de statut interdit.
- ✅ **Des logs** : un fichier pour tout (`debug.log`), un fichier pour les erreurs (`erreurs.log`).

### Niveau 2 : la méthode Bullet Journal

- 📅 **Daily Log et Monthly Log** : les entrées d'un jour ou d'un mois.
- ⭐ **Les signifiants** : `*` pour une priorité, `!` pour une idée.
- 🔣 **L'affichage avec les symboles** : `•` à faire, `×` terminée, `>` migrée, `<` planifiée, nom barré si abandonnée, `○` événement, `–` note.
- ➡️ **La migration** de toutes les tâches en cours d'un jour vers un autre, ou d'un mois vers le suivant.

Exemple de Daily Log affiché par la bibliothèque :

```text
16/12/2026
* • Réviser
× Faire les courses
○ Réunion (25/12/2026 à 14h30)
! – Une idée
```

---

## 4. Captures d'écran

### La démonstration (`python main.py`)

Elle crée des entrées, termine, abandonne et supprime des tâches, puis affiche le Daily Log avec les symboles. Elle migre ensuite les tâches non faites au lendemain et affiche le Monthly Log. Elle se termine sur deux erreurs volontaires.

![Démonstration de la bibliothèque](docs/images/demo.png)

### Les tests et les vérifications

100 tests réussis. flake8 (PEP 8) et pydocstyle (docstrings) n'affichent rien : aucune remarque.

![Tests et vérifications](docs/images/tests.png)

### La couverture des tests

Les tests exécutent 99 % des lignes de la bibliothèque.

![Couverture des tests](docs/images/couverture.png)

### La vérification automatique sur GitHub (CI)

À chaque envoi de code, GitHub relance les tests et les vérifications. Toutes les fusions dans `main` sont vertes.

![Vérification automatique](docs/images/ci.png)

### Nos Pull Requests

Chaque partie du projet a été ajoutée par une Pull Request.

![Pull Requests fusionnées](docs/images/pull-requests.png)

---

## 5. Comment le code est construit

### Les classes

```mermaid
classDiagram
    direction TB
    class Entree {
        <<abstraite>>
        +id : str
        +nom : str
        +description : str
        +date_creation : datetime
        +date_log : date
        +signifiant : Signifiant
        +symbole* : str
        +ligne() str
    }
    class Tache {
        -_statut : StatutTache
        +statut : StatutTache
        +est_en_cours : bool
        +terminer()
        +abandonner()
        +migrer(nouvelle_date)
        +planifier(nouvelle_date)
    }
    class Evenement {
        +date_evenement : date
        +heure : time
    }
    class Note
    class Journal {
        -_entrees : dict
        +ajouter_entree(entree)
        +trouver_entree(id)
        +supprimer_entree(id)
        +lister_taches_en_cours()
        +entrees_du_jour(jour)
        +entrees_du_mois(annee, mois)
        +afficher_jour(jour)
        +afficher_mois(annee, mois)
        +migrer_entree(id, date)
        +migrer_taches_du_jour(jour, nouveau_jour)
        +migrer_taches_du_mois(annee, mois)
    }
    class StatutTache {
        <<énumération>>
        A_FAIRE
        TERMINEE
        MIGREE
        PLANIFIEE
        ABANDONNEE
    }
    class Signifiant {
        <<énumération>>
        PRIORITE
        IDEE
    }
    Entree <|-- Tache
    Entree <|-- Evenement
    Entree <|-- Note
    Journal o-- Entree : contient
    Tache --> StatutTache
    Entree --> Signifiant
```

### La vie d'une tâche

```mermaid
stateDiagram-v2
    direction LR
    [*] --> AFaire : création
    state "En cours" as EnCours {
        AFaire --> Migree : migrer(date)
        AFaire --> Planifiee : planifier(date)
        Migree --> Planifiee : planifier(date)
        Planifiee --> Migree : migrer(date)
    }
    EnCours --> Terminee : terminer()
    EnCours --> Abandonnee : abandonner()
    Terminee --> [*]
    Abandonnee --> [*]

    AFaire : à faire •
    Migree : migrée >
    Planifiee : planifiée <
    Terminee : terminée ×
    Abandonnee : abandonnée (barrée)
```

Tant qu'elle est en cours, une tâche peut être migrée ou planifiée autant de fois qu'on veut, à une date **après** sa date actuelle. Une tâche terminée ou abandonnée ne peut plus changer : essayer donne une `TransitionInterditeError`.

### Nos erreurs

```mermaid
classDiagram
    direction LR
    Exception <|-- BulletJournalError
    BulletJournalError <|-- NomVideError
    BulletJournalError <|-- DateInvalideError
    BulletJournalError <|-- TransitionInterditeError
    BulletJournalError <|-- EntreeIntrouvableError
```

Toutes nos erreurs héritent de `BulletJournalError`. Un seul `except BulletJournalError` les attrape donc toutes. Chaque erreur est aussi notée automatiquement dans les logs.

---

## 6. Comment on s'est organisés

### La répartition

| Qui | Ce qu'il a fait |
| --- | --- |
| **Adam** | La structure du projet et les premières classes (`Entree`, `Tache`, `Evenement`, `Note`, `Journal`), la démonstration. Au niveau 2 : les signifiants et les symboles (partie A). |
| **Yanis** | Les outils (`requirements.txt`), le journal de bord, les erreurs personnalisées, les cinq statuts des tâches et leurs règles, la suppression et la liste des tâches en cours, les premiers tests. Au niveau 2 : la migration (partie C), l'affichage d'un log et les finitions. |
| **Naim** | Les événements, les notes, les logs, la vérification automatique (CI), la documentation et l'installation avec Anaconda, la validation des saisies. Au niveau 2 : le Daily Log et le Monthly Log (partie B). |

### La chronologie

| Date | Qui | Étape | Pull Requests |
| --- | --- | --- | --- |
| 5 décembre | Adam | Structure du projet et premières classes | – |
| 12 décembre | Yanis | Outils, journal de bord, tâches complètes, erreurs, 25 tests | #2, #3 |
| 15 décembre | Naim | Événements, notes, logs, CI, documentation : **niveau 1 fini** | #4 à #9 |
| 17 décembre | Naim et Adam | Niveau 2 : Daily et Monthly Log (B), signifiants et symboles (A) | #10 à #12 |
| 18 décembre | Yanis | Niveau 2 : migration (C), affichage, finitions : **niveau 2 fini** | #13 à #15 |

### Deux façons de travailler

- **Au niveau 1, chacun son tour.** Celui qui reprenait lisait la dernière séance du journal de bord et sa « prochaine étape ».
- **Au niveau 2, en même temps.** Le travail a été découpé en trois parties indépendantes (A, B, C), une par personne, chacune sur sa branche. Les parties B et C modifiaient le même fichier (`journal.py`) : chacun a ajouté ses méthodes à la fin, et B a été fusionnée en premier pour éviter les conflits.

### Nos outils

| Outil | À quoi il nous a servi |
| --- | --- |
| **Git et GitHub** | Historique du code, branches, Pull Requests et relecture |
| **GitHub Actions** | Vérification automatique à chaque envoi |
| **VS Code** | Écrire et lancer le code |
| **venv ou Anaconda** | Un environnement Python 3.11 séparé, avec les mêmes outils pour tous |
| **pytest, flake8, pydocstyle** | Tests, PEP 8, docstrings |

---

## 7. Nos choix techniques

| Choix | Pourquoi |
| --- | --- |
| **`Entree` est une classe abstraite** | On ne crée jamais une « entrée » seule, mais toujours une tâche, un événement ou une note. Python refuse `Entree(...)`. |
| **Héritage et polymorphisme** | `nom`, `description` et les dates sont écrits une seule fois, dans `Entree`. La même méthode `ligne()` affiche `•`, `○` ou `–`, car chaque classe donne son propre `symbole`. |
| **Un identifiant unique (UUID)** | Deux tâches peuvent avoir le même nom, ou revenir de jour en jour par migration. On les retrouve donc par identifiant, jamais par nom. |
| **Un dictionnaire `{identifiant: entrée}`** | Retrouver ou supprimer une entrée est immédiat, sans parcourir toute la liste. |
| **Le statut est protégé (encapsulation)** | On ne peut pas écrire `tache.statut = ...` : il faut passer par `terminer()`, `migrer()`, etc., qui vérifient les règles. |
| **Des énumérations (`Enum`)** | `StatutTache` et `Signifiant` listent les seules valeurs possibles : une faute de frappe est signalée tout de suite. |
| **De vraies dates** | Une date écrite en texte (`"2026-12-25"`) est refusée. Avec de vraies dates, Python peut comparer et trier les jours. |
| **Une migration « tout ou rien »** | La date est vérifiée avant de déplacer la moindre tâche. Une erreur ne laisse jamais le journal à moitié migré. |
| **Seules les tâches se migrent** | Une note n'a pas de méthode `migrer()`. Demander au journal de migrer une note donne une `TransitionInterditeError`. |
| **Des logs discrets** | Une bibliothèque n'écrit rien tant que le programme ne l'a pas demandé : il faut appeler `configurer_logs()`. |

---

## 8. Qualité du code

| Exigence du sujet | Ce qu'on a fait |
| --- | --- |
| Tests unitaires avec pytest | 100 tests, dont ceux du cycle de vie des tâches, de la migration et des cas d'erreur |
| Couverture | 99 % des lignes exécutées par les tests (mesuré avec `coverage`) |
| PEP 8 | Vérifié par flake8 : aucune remarque |
| Docstrings | Sur chaque module, classe et méthode, vérifiées par pydocstyle |
| Type hints | Sur toutes les fonctions, méthodes et attributs |
| Exceptions personnalisées | 5 erreurs, toutes notées dans les logs |
| Logs | `logs/debug.log` (tout) et `logs/erreurs.log` (`ERROR` et `CRITICAL`) |
| CI | GitHub Actions lance pytest, flake8 et pydocstyle à chaque push |

Les tests des logs écrivent dans un dossier temporaire : lancer les tests ne salit jamais les vrais fichiers de `logs/`.

---

## 9. Difficultés rencontrées

| Difficulté | Solution |
| --- | --- |
| Sur Mac, `python3` lançait un vieux Python 3.9, et le code plantait dès le début. | Un environnement Python 3.11 avec Anaconda ou venv, expliqué dans le README. |
| flake8 signalait des espaces, des lignes vides et des lignes trop longues. | Corriger la présentation avant chaque envoi. La CI le vérifie aussi. |
| pydocstyle est fait pour l'anglais et refusait des docstrings françaises correctes. | L'option `--convention=google`, qui retire cette règle. |
| Deux personnes devaient modifier `journal.py` en même temps. | Chacun ajoute ses méthodes à la fin du fichier, et une partie est fusionnée avant l'autre. |
| `Tache(None, "x")` donnait un message incompréhensible, et `Tache("a", None)` affichait `Tâche : a - None`. | Une vérification dans `Entree`, qui protège d'un coup les trois sortes d'entrées. |
| Ajouter le signifiant à une entrée ne suffisait pas à l'afficher. | L'utiliser aussi dans `ligne()`, puis écrire `ligne()` une seule fois dans `Entree`. |

**Limites connues**

- Le journal reste en mémoire : il n'est pas sauvegardé quand le programme s'arrête.
- Une tâche migrée est **déplacée** vers son nouveau jour. Dans un carnet papier, on la recopierait et l'ancien jour garderait un `>`.
- Le texte barré d'une tâche abandonnée s'affiche bien dans le terminal de VS Code et sur Mac, mais pas toujours dans une vieille fenêtre PowerShell.

---

## 10. Installer et utiliser

Il faut Python 3.11 ou plus récent.

```bash
python -m venv .venv
.venv\Scripts\activate            # sur Mac : source .venv/bin/activate
python -m pip install -r requirements.txt

python main.py                    # la démonstration
python -m pytest                  # les tests
```

Le README détaille aussi l'installation avec Anaconda.

Exemple d'utilisation :

```python
from datetime import date

from bullet_journal.entree import Signifiant
from bullet_journal.journal import Journal
from bullet_journal.tache import Tache

journal = Journal()
reviser = Tache("Réviser", "Python", date(2026, 12, 14), Signifiant.PRIORITE)
journal.ajouter_entree(reviser)

print(journal.afficher_jour(date(2026, 12, 14)))   # 14/12/2026
                                                   # * • Réviser
journal.migrer_taches_du_jour(date(2026, 12, 14), date(2026, 12, 15))
print(reviser.statut.value)                         # migrée
```

Le [README](README.md) donne d'autres exemples : la partie « Utiliser la bibliothèque » pour le niveau 1 et le Daily ou Monthly Log, la séance du 18 décembre pour la migration et l'affichage.

---

## 11. Bilan

Les niveaux 1 et 2 sont faits, testés et documentés. Le projet nous a fait pratiquer :

- **la programmation orientée objet** : classe abstraite, héritage, polymorphisme, encapsulation, énumérations ;
- **la qualité** : tests unitaires, PEP 8, docstrings, type hints, logs, exceptions personnalisées ;
- **le travail en équipe** : branches, Pull Requests, relecture, intégration continue, et un journal de bord pour reprendre le travail des autres.
