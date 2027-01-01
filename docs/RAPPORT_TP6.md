# Rapport du TP6 : Docker

Aniss Fahdi, 5IIR G1, Oranger

## Mesures

Les mesures ont été faites sur le dépôt fourni avec le kit du TP6. J'ai ensuite ajouté Docker à mon propre dépôt.

| Mesure | Valeur |
|---|---|
| contexte v1 sans .dockerignore | 468.02kB |
| contexte v1 avec .dockerignore | 2.05kB |
| taille v1 | 769MB |
| v1 à froid (s) | 75.5 |
| v1 après api/main.py (s) | 72.2 |
| taille v2 | 597MB |
| v2 à froid (s) | 70.5 |
| v2 après api/main.py (s) | 2.1 |
| v2 après requirements-api.txt (s) | 86.8 |
| taille v3 | 614MB |

## Test de réception

```text
== Test de réception TP6 ==
1) Démarrage : docker compose up -d --wait --wait-timeout 180 --build
  [OK    ] docker compose up --wait (services healthy)
2) API
  [OK    ] GET /health répond 200 (code 200)
  [OK    ] l'API annonce son modèle ({"status":"OK","model":"tfidf-logreg (TP2, models/sentiment.joblib)"})
  [OK    ] POST /predict avis positif (pas NEGATIVE) ({"text":"Livraison rapide, produit conforme, très satisfait","label":"POSITIVE",)
  [OK    ] POST /predict avis négatif (pas POSITIVE) ({"text":"Produit cassé et service injoignable, à fuir","label":"NEGATIVE","score)
  [OK    ] POST /predict texte vide refusé (422) (code 422)
3) Interface
  [OK    ] Streamlit répond (/_stcore/health) (code 200)
4) Hygiène de l'image
  [OK    ] l'API ne tourne pas en root (uid 10001)
  [OK    ] aucun .env dans l'image

5) Arrêt : docker compose down

Résultat : 9/9 vérifications réussies
```

## Questions

**Q1. Le cache.** Docker travaille par couches. Si une couche change, toutes les suivantes sont refaites. Dans la version 1, le code est copié avant l'installation, donc tout est refait. Dans la version 2, l'installation vient avant le code. Si je change `requirements-api.txt`, l'installation est refaite.

**Q2. Le réseau.** Dans un conteneur, `127.0.0.1` veut dire le conteneur lui-même. Il faut `0.0.0.0` pour être joint de l'extérieur. La page utilise `http://api:8000`, car `api` est le nom du service. `localhost` serait son propre conteneur.

**Q3. Les deux étapes.** Non, la version 3 n'est pas plus petite : 614 Mo contre 597 Mo pour la version 2. Les bibliothèques comme scikit-learn prennent presque toute la place. Deux étapes aident beaucoup quand il faut un compilateur pour construire, mais pas pour lancer.

**Q4. Le modèle.** Avec un volume, je change le modèle sans refaire l'image et l'image reste légère. Mais il faut fournir le fichier à part, et le code et le modèle peuvent ne plus correspondre. En production, je le mets dans l'image si je veux une version fixe et facile à remettre.

**Q5. Les secrets.** Sans `.dockerignore`, le fichier `.env` est dans l'image et tout le monde peut le lire. L'image contient aussi des fichiers inutiles comme Git et les données. Une clé se donne au lancement, avec un fichier d'environnement qui n'est pas dans Git.

## Difficultés

- Sans le modèle, l'API s'arrête avec `FileNotFoundError: /models/sentiment.joblib non trouvé`. Il faut monter le dossier `models`.
- Avec `--host 127.0.0.1`, l'API ne répond pas depuis le PC. Il faut `0.0.0.0`.
- Dans mon dépôt, l'API utilise aussi le dossier `sentiment_app`. Je l'ai ajouté dans le `Dockerfile`.

## Répartition du travail

Pas de deuxième membre dans ce dépôt.
