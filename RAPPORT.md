# Rapport du TP5 : MLflow et DVC

Aniss Fahdi, 5IIR G1, Oranger

| n-grammes | F1 macro | Essai MLflow |
|---|---|---|
| 1-1 | 0.8445 | af511057dbb0405780bcc0703a423aa1 |
| 1-2 | 0.8368 | 9aeea7de2295456cb5e378fff91ee6a2 |
| 1-3 | 0.7693 | 5ddeddcc4cc94766b99a4dea66904edb |

1. Le F1 macro traite les deux classes de la même façon.
2. Les mots seuls gagnent, car le jeu est petit.
3. Les paramètres et le score sont dans Overview, le fichier metrics.json est dans Artifacts.
4. L'alias champion permet de changer de modèle sans changer le code.
5. Un code non nul arrête la CI.
6. Le fichier .dvc contient l'empreinte des données, pas les données.
7. dvc pull remet les données depuis le stockage partagé.
8. deps : besoins. params : réglages. outs : résultats. metrics : scores.
9. Avec min_df = 3, seul train est refait. Le F1 est de 0,8312.
10. master est la version de Git, workspace est l'état actuel.

Tests : 33 passed in 146.96s (0:02:26)

Le seuil de 0,80 accepte mes bons modèles et refuse les modèles faibles comme celui à 0,7693.
