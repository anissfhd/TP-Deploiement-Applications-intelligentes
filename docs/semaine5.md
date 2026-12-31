# Semaine 5 : l'interface

## 1. Pourquoi l'interface n'importe-t-elle jamais `predict()` ni le fichier `.joblib` ?

L'interface passe par l'API. On peut donc changer le modèle sans toucher à la page.
Les règles restent aussi au même endroit.

## 2. Que montre l'interface quand le modèle hésite ?

Elle dit « Je ne sais pas » et demande l'avis d'une personne.
C'est mieux qu'une réponse forcée, car une réponse fausse peut tromper l'utilisateur.

## 3. Que voit l'utilisateur quand l'API tombe ?

Il voit « API injoignable » et la commande à lancer. La page ne plante pas.
Dans le fichier d'exemple, 1 avis sur 6 part vers une personne.
