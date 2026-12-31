# Fiche de cadrage : Priorisation des avis négatifs

## Besoin en une phrase (obligatoire)

Repérer les avis négatifs pour y répondre en premier.

## Utilisateur final (obligatoire)

L'équipe du service client, qui lit les avis chaque jour.

## Approche retenue (obligatoire)

- [ ] Règles métier
- [x] Machine learning
- [ ] RAG
- [ ] Modèle génératif seul

## Justification (obligatoire)

(a) Les avis ont déjà une note, donc les étiquettes sont faciles à obtenir. (c) Il y a des milliers d'avis, et un petit modèle coûte presque rien par avis. (d) Une erreur retarde seulement la réponse.

## Données nécessaires et leur origine (obligatoire)

Un jeu public d'avis en français et un export du site sans les noms des clients.

## Métrique de succès et seuil d'acceptation (obligatoire)

Rappel sur la classe négative, sur des avis jamais vus. Je veux au moins 0,90.

## Conséquence d'une erreur et validation humaine prévue (obligatoire)

Un client mécontent attend un peu plus. L'agent peut corriger le classement à la main.

## Risques éthiques ou de confidentialité (obligatoire)

Un avis peut contenir un nom ou un numéro de commande. Il faut les enlever avant le stockage.

## Approche écartée et pourquoi (facultatif)

Les règles par mots. Elles ne comprennent pas la négation ni l'ironie.
