# Ma liste de films à voir

La page charge déjà les films depuis l’API Python. Ajoute leur année de sortie côté serveur, puis affiche-la sur chaque carte. Compte environ 40 minutes.

## Démarrer

Sur GitHub, copie l’adresse du dépôt dans **Code**, puis clone-le avec `git clone`. Si tu as déjà le dépôt, mets `main` à jour. Depuis le dossier du projet, lance `python serveur.py` et ouvre [la liste de films](http://127.0.0.1:8013).

Ouvre l’onglet **Réseau** des outils de développement, puis recharge la page. Sélectionne la requête `/api/films`. Repère sa méthode, son statut HTTP et les titres dans la réponse JSON. Dans `serveur.py`, lis les conditions sur `methode` et `chemin` dans `traiter_requete`. Quel `return` correspond à la réponse ?

Dans [Swagger UI](http://127.0.0.1:8013/docs), ouvre `GET /api/films` et clique sur **Try it out**, puis sur **Execute**. Relance la requête une fois avec `cas=vide` et une fois avec `cas=panne`. Compare les URL, les statuts HTTP et les réponses JSON.

## Ajouter les années côté serveur

Dans `films.py`, ajoute la clé `annee` aux trois dictionnaires de la liste `FILMS` :

| Film | Année |
| --- | ---: |
| Le Voyage de Chihiro | 2001 |
| Kirikou et la Sorcière | 1998 |
| Les Triplettes de Belleville | 2003 |

Arrête le serveur avec `Ctrl+C` et relance `python serveur.py`. Recharge la page. Dans **Réseau**, vérifie que la réponse de `/api/films` contient les années. Elles n’apparaissent pas encore sur les cartes.

## Afficher les années sur les cartes

Le `<template id="carte-film">` contient le HTML d’une carte. Le navigateur ne l’affiche pas directement. Dans `web/rendu.js`, la variable `modele` désigne ce `<template>`. Pour chaque film, `carteFilm` copie son contenu avec `modele.content.cloneNode(true)` et remplit la copie. Dans `web/app.js`, `append()` ajoute la carte à la liste affichée.

1. Dans `web/index.html`, ajoute un emplacement pour l’année dans le `<template>` de la carte.
2. Dans `web/rendu.js`, complète `carteFilm` pour remplir cet emplacement quand le film a une année.
3. Recharge la page et vérifie que les trois années s’affichent. Ajoute un film avec le formulaire. Le formulaire ne fait pas de requête à l’API. Vérifie que cette carte n’affiche ni année, ni `undefined`, ni `null`.

<details>
<summary>Indice pour le rendu</summary>

Donne une classe à l’emplacement de l’année. Sélectionne-le dans la copie du contenu du `<template>`, comme pour `.titre`. Si le film a une année, écris `film.annee` avec `textContent`.

</details>

## Retrouver l’année dans le code et la page

Choisis un film. Repère son année dans `films.py`, puis dans la réponse JSON de `/api/films`. Montre la ligne de `carteFilm` qui l’écrit dans la carte et retrouve l’élément dans l’onglet **Éléments**.
