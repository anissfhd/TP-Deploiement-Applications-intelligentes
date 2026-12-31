# Semaine 3 : l'API

## 1. Pourquoi l'API refuse-t-elle de démarrer sans le modèle ?

Sans modèle, elle ne sert à rien. Je préfère voir l'erreur tout de suite, avant l'arrivée des clients.
Le message dit aussi quelle commande lancer.

## 2. Un texte vide est refusé deux fois. Est-ce redondant ?

Non. Pydantic protège l'API. La fonction predict() se protège aussi, car on peut l'appeler sans passer par l'API.
En plus, trois espaces passent Pydantic, et c'est predict() qui les bloque.
