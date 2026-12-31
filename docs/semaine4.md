# Semaine 4 : tests et qualité

## 1. Couverture

- Avant : 91 pour cent. Les lignes manquantes étaient les pannes de l'API.
- Après : 100 pour cent. J'exclus seulement le lancement à la main.

## 2. Défauts trouvés

| Symptôme | Test | Correction |
|---|---|---|
| Un texte d'espaces donne une autre forme d'erreur | test_limites | Contrôle dans le schéma |
| Un mot inconnu reçoit une étiquette | essai à la main | Réponse INDETERMINE |
| Une panne ValueError donne 422 | test_integration | Toujours 500 |

## 3. Seuil

- À 0,50 : 58 réponses et 7 erreurs.
- À 0,60 : 42 réponses et 2 erreurs.
- Je garde 0,60. Les 16 autres avis, soit 28 pour cent, vont à une personne.

## 4. Jeu d'or

- 11 avis justes, 6 abstentions et 3 erreurs déclarées.
- Le modèle ne comprend pas la négation.

## 5. Outils

- Au départ, ruff faisait 11 remarques et mypy aucune.
- Ils n'avaient signalé aucun des trois défauts. Il faut donc aussi des tests.

## 6. Biais

Les avis avec un retournement sont moins bien classés : 7 erreurs sur 17.
La longueur n'est pas la cause, car les 10 avis longs et directs sont tous justes.
