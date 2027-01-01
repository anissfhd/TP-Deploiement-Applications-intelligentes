"""Exécute le pipeline en local, sans cluster.

Usage : python lancer.py [seuil] [--cache]
L'écran montre l'essentiel ; le journal complet est dans journal.txt.
"""
import re
import sys
import time

UTILE = re.compile(r"avis, test|F1|promu|finished with|Skipping|Durée|Error|Traceback")


class Filtre:
    """Écrit tout dans journal.txt et n'affiche que les lignes utiles."""

    def __init__(self, ecran, journal):
        self.ecran, self.journal = ecran, journal

    def write(self, texte):
        self.journal.write(texte)
        for ligne in texte.splitlines():
            if UTILE.search(ligne):
                self.ecran.write(ligne.strip() + "\n")
        return len(texte)

    def flush(self):
        self.ecran.flush()
        self.journal.flush()


journal = open("journal.txt", "w", encoding="utf-8")
sys.stdout = Filtre(sys.stdout, journal)
sys.stderr = Filtre(sys.stderr, journal)

from kfp import local  # noqa: E402  (après la mise en place du filtre)

from pipeline import pipeline_sentiment  # noqa: E402

# Adaptation à Windows : chemins avec des barres obliques
from pathlib import Path
from kfp.local import subprocess_task_handler as executeur

sys.executable = Path(sys.executable).as_posix()
SOURCE = (Path(__file__).parent / "data/demo_reviews.csv").resolve().as_posix()
lancer_origine = executeur.run_local_subprocess

def lancer_windows(full_command, env_vars=None):
    propre = [a.replace(chr(92) * 2, "/") if a.startswith("{") else a for a in full_command]
    return lancer_origine(propre, env_vars)

executeur.run_local_subprocess = lancer_windows

options = [a for a in sys.argv[1:] if a != "--cache"]
seuil = float(options[0]) if options else 0.80
cache = "--cache" in sys.argv

local.init(runner=local.SubprocessRunner(use_venv=False), enable_caching=cache)
debut = time.perf_counter()
pipeline_sentiment(source=SOURCE, seuil=seuil)
print(f"Durée : {time.perf_counter() - debut:.1f} s (seuil {seuil}, cache {'actif' if cache else 'inactif'})")
