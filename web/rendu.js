const modele = document.querySelector('#carte-film');

export function carteFilm(film) {
  const carte = modele.content.cloneNode(true);
  carte.querySelector('.titre').textContent = film.titre;
  carte.querySelector('.statut').textContent = film.statut;
  return carte;
}
