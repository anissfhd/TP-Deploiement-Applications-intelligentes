# Semaine 6 : le paquet

## 1. Pourquoi le modèle n'est-il pas dans la roue ?

Le modèle change plus souvent que le code. Il peut aussi être lourd.
Le paquet le cherche dans `models/`, ou avec la variable `SENTIMENT_MODELE`.

## 2. Qu'est-ce qui a changé dans `api/model.py` ?

L'API importe maintenant `sentiment_app.predict`. Elle ne modifie plus `sys.path`.
C'est mieux, car le code marche depuis n'importe quel dossier.

## 3. Que faut-il fournir à la roue ?

Il faut lui donner le chemin du modèle.
scikit-learn est fixé en 1.5, car le modèle a été sauvegardé avec cette version.
