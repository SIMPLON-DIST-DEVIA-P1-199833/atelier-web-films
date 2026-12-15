# Ma liste de films à voir

La page charge déjà les films depuis l’API Python. Ajoute leur année de sortie, puis montre comment cette valeur arrive dans la carte affichée. **Durée : environ 40 min.**

## Démarrer

Clone le dépôt avec `git clone` en utilisant l’adresse indiquée dans **Code** sur GitHub. Si tu as déjà cloné le dépôt, récupère la version à jour de `main` avant de commencer. Dans le dossier du projet, lance `python serveur.py`, puis ouvre [la liste de films](http://127.0.0.1:8013).

Ouvre l’onglet **Réseau** des outils de développement et recharge la page. Sélectionne `/api/films` et repère la méthode, le statut HTTP et les titres dans la réponse JSON. Dans `serveur.py`, retrouve les conditions sur `methode` et `chemin` dans `traiter_requete`, puis le `return` qui correspond à la réponse observée.

Dans [Swagger UI](http://127.0.0.1:8013/docs), ouvre `GET /api/films` et clique sur **Try it out**, puis **Execute**. Relance la requête avec `cas=vide`, puis `cas=panne`. Compare l’URL, le statut HTTP et le corps JSON des trois réponses.

## Ajouter les années côté serveur

Dans `films.py`, ajoute la clé `annee` aux trois dictionnaires de la liste `FILMS` :

| Film | Année |
| --- | ---: |
| Le Voyage de Chihiro | 2001 |
| Kirikou et la Sorcière | 1998 |
| Les Triplettes de Belleville | 2003 |

Arrête le serveur avec `Ctrl+C`, relance `python serveur.py`, puis recharge la page. Vérifie dans **Réseau** que la réponse de `/api/films` contient les années, même si les cartes ne les affichent pas encore.

## Afficher les années sur les cartes

Le navigateur n’affiche pas le contenu d’un `<template>`. Dans `web/rendu.js`, `modele.content.cloneNode(true)` copie le contenu du modèle pour chaque film. Le JavaScript remplit la copie, puis l’ajoute à la liste affichée.

1. Dans `web/index.html`, ajoute un emplacement pour l’année dans le `<template>` de la carte.
2. Dans `web/rendu.js`, remplis cet emplacement dans `carteFilm` quand le film a une année.
3. Recharge la page et vérifie que les trois années s’affichent. Ajoute ensuite un film avec le formulaire. Ce film est ajouté à la page sans passer par l’API : sa carte doit s’afficher sans année et sans afficher `undefined` ou `null`.

<details>
<summary>Indice pour le rendu</summary>

Donne une classe à l’emplacement de l’année. Dans la copie du modèle, sélectionne cet élément comme tu le fais pour `.titre`. Si `film.annee` est renseigné, écris la valeur avec `textContent`.

</details>

## Montrer le trajet d’une année

Choisis un film et montre où son année est définie dans `films.py`, où elle apparaît dans la réponse JSON de `/api/films`, puis quelle ligne de `carteFilm` l’écrit dans la carte. Retrouve l’élément correspondant dans l’onglet **Éléments**.
