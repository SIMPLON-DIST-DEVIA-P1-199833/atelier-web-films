import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

WEB = Path(__file__).resolve().parent / "web"


class GestionnaireHTTP(SimpleHTTPRequestHandler):
    def __init__(self, request, client_address, server, *, traiter_requete):
        self.traiter_requete = traiter_requete
        super().__init__(request, client_address, server, directory=WEB)

    def repondre(self):
        url = urlsplit(self.path)
        if url.path == "/api" or url.path.startswith("/api/"):
            cas = parse_qs(url.query).get("cas", [""])[0]
            statut, donnees = self.traiter_requete(self.command, url.path, cas)
            self.envoyer_json(statut, donnees)
        elif self.command == "GET":
            super().do_GET()
        elif self.command == "HEAD":
            super().do_HEAD()
        else:
            self.send_response(405)
            self.send_header("Allow", "GET, HEAD")
            self.send_header("Content-Length", "0")
            self.end_headers()

    do_GET = do_HEAD = do_POST = do_PUT = do_PATCH = do_DELETE = do_OPTIONS = repondre

    def envoyer_json(self, statut, donnees):
        corps = json.dumps(donnees, ensure_ascii=False).encode("utf-8")
        self.send_response(statut)
        if statut == 405:
            self.send_header("Allow", "GET")
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(corps)


def demarrer(traiter_requete):
    gestionnaire = partial(GestionnaireHTTP, traiter_requete=traiter_requete)
    with ThreadingHTTPServer(("127.0.0.1", 8013), gestionnaire) as serveur:
        print("Ma liste de films à voir : http://127.0.0.1:8013", flush=True)
        try:
            serveur.serve_forever()
        except KeyboardInterrupt:
            pass
