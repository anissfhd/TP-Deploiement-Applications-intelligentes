# Journal des versions

Le numéro de version suit les TP : 0.N.0 à la fin du TP N. Chaque version publiée porte une étiquette Git `v0.N.0`.

## Non publié

- Ajout de la fiche modèle.
- Docker et Docker Compose (étiquette `tp6`).
- RAG local, facultatif dans l'API (étiquette `tp7`).
- Pipeline Kubeflow (étiquette `tp8`).
- Projet MLflow et DVC dans `tp5_mlflow_dvc/`.

## 0.6.0 (TP6) : le paquet

- Le projet s'installe avec pip et donne la commande `sentiment`.
- Le code de prédiction est dans `sentiment_app/`.
- La CI construit la roue et l'essaie hors du dépôt.

## 0.5.0 (TP5) : l'interface

- Page Streamlit : un avis, ou un fichier d'avis ; le client HTTP traduit chaque réponse de l'API.

## 0.4.0 (TP4) : tests et qualité

- Contrat d'entrée testé, abstention `INDETERMINE`, jeu d'or, tests d'intégration, contrat typé, ruff, mypy, pre-commit.

## 0.3.0 (TP3) : l'API

- FastAPI : `/health`, `/predict`, contrat Pydantic ; la CI entraîne le modèle avant les tests.

## 0.2.0 (TP2) : le modèle

- TF-IDF et régression logistique ; les métriques sont versionnées, le modèle ne l'est pas.

## 0.1.0 (TP1) : le cadrage

- Environnement Python 3.11, structure du dépôt, trois fiches de cadrage, dépôt GitHub à deux auteurs.
