from time import sleep

from _serveur_http import demarrer
from films import FILMS


def traiter_requete(methode, chemin, cas=""):
    if chemin != "/api/films":
        return 404, {"erreur": "Route introuvable."}

    if methode != "GET":
        return 405, {"erreur": "Méthode non autorisée."}

    if cas == "panne":
        return 503, {"erreur": "Service temporairement indisponible."}

    if cas == "vide":
        return 200, []

    if cas == "lent":
        sleep(1.5)

    return 200, FILMS


if __name__ == "__main__":
    demarrer(traiter_requete)
