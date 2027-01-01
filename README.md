# sentiment-app : mes TP 1 à 8

Aniss Fahdi, 5IIR G1, Oranger.
Cours « Développement et déploiement d'applications intelligentes ».

L'application lit un avis et dit s'il est positif ou négatif.

Pour télécharger le projet : `git clone https://github.com/anissfhd/TP-Deploiement-Applications-intelligentes.git`

## Installation (3 commandes)

```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell : .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Vérifier son installation

```bash
python scripts/check_setup.py    # diagnostic lisible : versions, dossiers, Git
pytest -q                        # mêmes vérifications sous forme de tests
```

La démarche complète de test, étape par étape, est dans `TESTS.md`.

## Où trouver chaque TP

| TP | Sujet | Où regarder |
| --- | --- | --- |
| 1 | Cadrage et environnement | `docs/cadrage/`, `scripts/` |
| 2 | Modèle | `src/`, `docs/semaine2.md` |
| 3 | API | `api/`, `docs/semaine3.md` |
| 4 | Tests et qualité | `tests/`, `docs/semaine4.md` |
| 5 | Page Streamlit | `ui/`, `docs/semaine5.md` |
| 5 bis | MLflow et DVC | `tp5_mlflow_dvc/` |
| 6 | Paquet Python | `sentiment_app/`, `docs/semaine6.md` |
| 6 bis | Docker | `Dockerfile`, `docker-compose.yml`, `docs/RAPPORT_TP6.md`, étiquette `tp6` |
| 7 | RAG local | `rag/`, `llm/`, `docs/RAPPORT_TP7.md`, étiquette `tp7` |
| 8 | Kubeflow Pipelines | `tp8/`, `docs/RAPPORT_TP8.md`, étiquette `tp8` |

Mes comptes rendus (notebook et PDF) sont dans `comptes_rendus/`, un par TP. Les TP 5 et 6 en ont deux.

## Lancer l'application

Il faut d'abord créer le modèle :

```bash
python src/make_demo.py
python src/train.py
```

Puis, avec Docker (sous PowerShell, `Copy-Item` remplace `cp`) :

```bash
cp .env.example .env
docker compose up -d --build --wait
python scripts/smoke_test.py
```

La page est à l'adresse http://localhost:8501.

## À savoir

- Le modèle et le fichier `.env` ne sont pas dans Git.
- Le RAG est facultatif. Il demande `requirements-rag.txt` et Ollama. Sans lui, l'API marche quand même.
- Les données DVC sont dans un dossier de mon PC. Ailleurs, `dvc pull` ne marche pas. Il faut d'abord lancer `python src/make_demo.py`, puis `dvc repro`.
- Un test échoue : `test_each_member_has_committed`. Il demande les commits de deux personnes.

## Membres du binôme

| Rôle | Nom | Identifiant GitHub | Travail de la semaine 1 |
| --- | --- | --- | --- |
| Membre A | Aniss Fahdi | à ajouter | Fiches, environnement et dépôt |
| Membre B | aucun, travail seul | | |
