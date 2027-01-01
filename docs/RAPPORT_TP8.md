# Rapport du TP8 : Kubeflow Pipelines

Aniss Fahdi, 5IIR G1, Oranger

Le pipeline prépare les données, entraîne quatre modèles, choisit le meilleur et le promeut s'il dépasse le seuil. Sinon, il affiche un refus.

## Scores

| Réglage | F1 macro |
|---|---|
| ngram_max = 1 | 0,8445 |
| ngram_max = 2 | 0,8368 |
| ngram_max = 3 | 0,7693 |
| ngram_max = 4 | 0,7564 |

Le modèle le plus simple gagne.

## Durées

| Lancement | Durée |
|---|---|
| Premier, trois modèles | 48,1 s |
| Avec le cache, première fois | 45,4 s |
| Avec le cache, sans changement | 0,0 s |
| Avec le cache et un quatrième modèle | 14,9 s |
| Version finale, seuil 0,85 : refus affiché | 47,0 s |
| Version finale, seuil 0,80 : modèle promu | 41,7 s |

## Questions

Le fichier `TP8_enonce.md` n'était pas dans les documents du cours. Je réponds donc aux points posés dans la démarche.

**1. À quoi sert un pipeline ?** Il lance toutes les étapes dans le bon ordre. On évite d'oublier une étape à la main.

**2. Pourquoi les imports sont dans les fonctions ?** Chaque étape tourne toute seule, dans son propre conteneur. Elle doit donc tout importer elle-même.

**3. À quoi sert `ParallelFor` ?** Il répète l'entraînement avec plusieurs réglages. `Collected` rassemble ensuite les résultats.

**4. Quel est l'avantage du cache ?** Une étape qui n'a pas changé n'est pas refaite. On gagne du temps.

**5. Différence avec le TP5 ?** Au TP5, je lançais les scripts et je choisissais avec MLflow. Ici, tout est automatique.

## Non réalisé

J'ai lancé le pipeline avec Python, sans l'image Docker. La partie facultative sur un cluster n'est pas faite, car mon PC a 8 Go de mémoire.
