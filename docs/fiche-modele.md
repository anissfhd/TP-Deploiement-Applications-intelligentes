# Fiche modèle : sentiment-app

## Identité du modèle

sentiment-app, version 0.6.0, entraîné le 31 décembre 2026. C'est un TF-IDF avec une régression logistique.

## Usage prévu

Le modèle aide le service client à trier les avis en français. Il dit si un avis est positif ou négatif.

## Usages exclus

- Prendre une décision sur une personne, par exemple un employé.
- Lire des avis médicaux ou des avis dans une autre langue.

## Données d'entraînement

290 avis inventés en français : 145 positifs et 145 négatifs. Ils parlent surtout de livraison et de produits. Les autres domaines ne sont pas couverts.

## Performances mesurées

F1 macro : 0,879. Rappel des négatifs : 0,931. Le seuil est de 0,60. L'API répond alors à 42 avis sur 58, avec 2 erreurs. Les 16 autres avis vont à une personne.

## Limites connues

Les 7 erreurs du jeu de test sont des avis qui changent de sens. La négation pose aussi problème : « Je ne recommande pas ce produit » est classé positif.

## Biais mesurés

Les avis avec un retournement sont moins bien servis : 7 erreurs sur 17. Les 41 avis directs n'ont aucune erreur.

## Explicabilité

Des mots comme « je » et « en » pèsent beaucoup dans le positif. « cassé » et « arrivée » pèsent dans le négatif. Le modèle dépend donc beaucoup de ses données.

## Conditions d'usage

Un humain lit tous les avis marqués INDETERMINE. Il vérifie aussi chaque réponse avant une action importante, comme un remboursement.

## Maintenance

Réentraîner quand les avis changent ou quand les erreurs augmentent. Garder scikit-learn 1.5. Le chemin du modèle se donne avec SENTIMENT_MODELE.
