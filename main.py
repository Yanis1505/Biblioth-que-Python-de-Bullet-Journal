"""Démonstration de la bibliothèque Bullet Journal."""

from datetime import date, timedelta

from bullet_journal.evenement import Evenement
from bullet_journal.exceptions import BulletJournalError
from bullet_journal.journal import Journal
from bullet_journal.logs import configurer_logs
from bullet_journal.note import Note
from bullet_journal.tache import Tache

configurer_logs()

journal = Journal()

reviser = Tache("Réviser Python", "Apprendre la POO")
courses = Tache("Faire les courses", "Acheter du pain")
sport = Tache("Aller courir", "30 minutes")
reunion = Evenement("Réunion", "Réunion avec le groupe", date(2026, 12, 10))
note = Note("Penser à terminer le projet")

for entree in (reviser, courses, sport, reunion, note):
    journal.ajouter_entree(entree)

print("--- Toutes les entrées ---")
for entree in journal.lister_entrees():
    print(entree)

print("--- On termine, on reporte et on supprime ---")
reviser.terminer()
courses.migrer(courses.date_log + timedelta(days=1))
journal.supprimer_entree(sport.id)

print("--- Tâches en cours ---")
for tache in journal.lister_taches_en_cours():
    print(tache)

aujourd_hui = date.today()
print(f"--- Daily Log du {aujourd_hui.strftime('%d/%m/%Y')} ---")
for entree in journal.entrees_du_jour(aujourd_hui):
    print(entree)

print(f"--- Monthly Log de {aujourd_hui.strftime('%m/%Y')} ---")
for entree in journal.entrees_du_mois(aujourd_hui.year, aujourd_hui.month):
    print(entree)

print("--- Exemple d'erreur ---")
try:
    reviser.abandonner()
except BulletJournalError as erreur:
    print("Erreur :", erreur)
