# Fiche de cadrage : Ordonnances incomplètes en pharmacie

## Besoin en une phrase (obligatoire)

Prévenir le pharmacien quand un champ obligatoire manque sur une ordonnance.

## Utilisateur final (obligatoire)

Le pharmacien, au moment où il saisit l'ordonnance.

## Approche retenue (obligatoire)

- [x] Règles métier
- [ ] Machine learning
- [ ] RAG
- [ ] Modèle génératif seul

## Justification (obligatoire)

(b) La liste des champs est connue. Une règle montre tout de suite le champ qui manque. (d) Une erreur peut toucher la santé du patient, donc je veux un résultat sûr et facile à expliquer.

## Données nécessaires et leur origine (obligatoire)

La liste officielle des champs obligatoires. Pour les tests, des ordonnances inventées.

## Métrique de succès et seuil d'acceptation (obligatoire)

Part des champs manquants trouvés sur 50 ordonnances inventées. Je veux 100 pour cent.

## Conséquence d'une erreur et validation humaine prévue (obligatoire)

Une ordonnance incomplète peut passer. Le pharmacien relit donc toujours avant de donner le médicament.

## Risques éthiques ou de confidentialité (obligatoire)

Ce sont des données de santé. Je n'utilise aucun vrai nom et rien ne sort de la pharmacie.

## Approche écartée et pourquoi (facultatif)

Le machine learning. Il demande beaucoup d'exemples et n'apporte rien de plus ici.
