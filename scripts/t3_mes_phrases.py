"""T3 : embeddings et matrice de similarités cosinus entre cinq phrases."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np  # noqa: E402

from rag.index import encoder  # noqa: E402

PHRASES = ['Comment lancer mon API ?', 'Démarrer le serveur FastAPI', 'Le modèle se trompe sur la négation', 'Une phrase avec ne pas est mal classée', 'Je mange une pizza ce soir']

vecteurs = encoder(PHRASES)
print(f"{len(PHRASES)} phrases, vecteurs de dimension {vecteurs.shape[1]}, "
      f"norme de la première : {np.linalg.norm(vecteurs[0]):.2f}\n")
print(np.round(vecteurs @ vecteurs.T, 2))
print()
for i, phrase in enumerate(PHRASES):
    print(f"  {i} : {phrase}")