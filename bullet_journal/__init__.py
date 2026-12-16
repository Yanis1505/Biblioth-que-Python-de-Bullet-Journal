"""Bibliothèque Python de Bullet Journal."""

import logging

# Une bibliothèque ne doit rien écrire tant que le programme qui l'utilise
# ne l'a pas demandé : sans configurer_logs(), les logs ne vont nulle part.
logging.getLogger(__name__).addHandler(logging.NullHandler())
