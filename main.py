"""Démonstration de la bibliothèque Bullet Journal."""

from datetime import date, time, timedelta

from bullet_journal.entree import Signifiant
from bullet_journal.evenement import Evenement
from bullet_journal.exceptions import BulletJournalError
from bullet_journal.export import exporter_mois
from bullet_journal.journal import Journal
from bullet_journal.logs import configurer_logs
from bullet_journal.note import Note
from bullet_journal.tache import Tache

configurer_logs()

journal = Journal()
aujourd_hui = date.today()
demain = aujourd_hui + timedelta(days=1)

reviser = Tache(
    "Réviser Python", "Apprendre la POO", signifiant=Signifiant.PRIORITE
)
courses = Tache("Faire les courses", "Acheter du pain")
sport = Tache("Aller courir", "30 minutes")
menage = Tache("Ranger la chambre", "Avant le week-end")
appel = Tache("Appeler mamie", "Pour les fêtes")
reunion = Evenement("Réunion", "Avec le groupe", aujourd_hui, time(14, 30))
note = Note("Penser à terminer le projet", signifiant=Signifiant.IDEE)

for entree in (reviser, courses, sport, menage, appel, reunion, note):
    journal.ajouter_entree(entree)

print("===== Niveau 1 : les entrées et les tâches =====")
print("--- Toutes les entrées ---")
for entree in journal.lister_entrees():
    print(entree)

print("--- On termine, on abandonne et on supprime ---")
reviser.terminer()
sport.abandonner()
journal.supprimer_entree(appel.id)

print("--- Tâches en cours ---")
for tache in journal.lister_taches_en_cours():
    print(tache)

print()
print("===== Niveau 2 : la méthode Bullet Journal =====")
print("--- Daily Log d'aujourd'hui, avec les symboles ---")
print(journal.afficher_jour(aujourd_hui))

print("--- Fin de journée : on migre les tâches en cours à demain ---")
migrees = journal.migrer_taches_du_jour(aujourd_hui, demain)
print(f"{len(migrees)} tâche(s) migrée(s)")
print()
print(journal.afficher_jour(aujourd_hui))
print()
print(journal.afficher_jour(demain))

print("--- Monthly Log du mois ---")
print(journal.afficher_mois(aujourd_hui.year, aujourd_hui.month))

print()
print("===== Niveau 3 : l'export en Markdown =====")
chemin = exporter_mois(
    journal,
    aujourd_hui.year,
    aujourd_hui.month,
    f"exports/monthly-log-{aujourd_hui.strftime('%Y-%m')}.md",
)
print(f"Monthly Log enregistré dans {chemin}")

print()
print("===== Exemples d'erreurs =====")
try:
    reviser.abandonner()
except BulletJournalError as erreur:
    print("Erreur :", erreur)
try:
    journal.migrer_entree(note.id, demain)
except BulletJournalError as erreur:
    print("Erreur :", erreur)
