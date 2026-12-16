import { carteFilm } from './rendu.js';

const liste = document.querySelector('#films');
const message = document.querySelector('#message-films');
const formulaire = document.querySelector('form');
const champTitre = document.querySelector('#titre');
const champStatut = document.querySelector('#statut');
const champAnnee = document.querySelector('#annee');

async function chargerFilms() {
  message.textContent = 'Chargement…';

  try {
    const reponse = await fetch('/api/films');
    if (!reponse.ok) {
      throw new Error(`Erreur HTTP ${reponse.status}`);
    }

    const films = await reponse.json();
    for (const film of films) {
      liste.append(carteFilm(film));
    }
    message.textContent = films.length === 0 ? 'Aucun film dans la liste du serveur.' : '';
  } catch (erreur) {
    message.textContent = 'Impossible de charger la liste du serveur.';
    console.error(erreur);
  }
}

formulaire.addEventListener('submit', (event) => {
  event.preventDefault();
  const titre = champTitre.value.trim();
  if (!titre) return;

  const film = { titre, statut: champStatut.value, annee: champAnnee.value };
  liste.append(carteFilm(film));
  formulaire.reset();
  champTitre.focus();
});

chargerFilms();
