# 11. Points lumineux

**Essayer** : touche le grand chiffre pour changer la forme des points.

**Tags** : texte, tableau de bord

**Quand** : sport, minuteur, compteur, musique, affichage de gare ou de score. Le chiffre devient le décor.

**Reconnaître** : fond noir, chiffres dessinés point par point, tuiles éclairées par le bas d'une couleur chacune : prune, cobalt, braise. Le reste du texte est petit, fin et blanc.

**À dire à Claude** : « des chiffres en matrice de points ». C'est une forme de typographie modulaire ; pour des lettres et d'autres modules, voir AFFICHAGE-14.

**Origine** : une application de course refaite en vidéo (chiffre en matrice de points, tuiles à lueur interne) et une vidéo sur le nom des styles. Dessin des chiffres et code originaux.

```html
<div class="tb tb-points" data-forme="rond">
  <button class="tu tb-points__grand" type="button" style="--lueur: #a3277f" aria-label="Distance 5,26 kilomètres, changer la forme des points"><span class="tu-doux">Distance</span><svg data-points="5,26"></svg><span class="tu-doux">kilomètres, +12 % sur 7 jours</span></button>
  <section class="tu" style="--lueur: #2f49d8"><p class="tu-doux">Allure</p><svg data-points="5:12" role="img" aria-label="5 minutes 12 au kilomètre"></svg></section>
  <section class="tu" style="--lueur: #cf4320"><p class="tu-doux">Pouls</p><svg data-points="148" role="img" aria-label="148 battements par minute"></svg></section>
</div>
```

```css
.tb-points { --page: #060607; --encre: #fff; --doux: #dcdce2; --rayon: 20px; grid-template-rows: minmax(0, 1.35fr) minmax(0, 1fr); }
.tb-points .tu { padding: 12px 16px; justify-items: start; align-content: space-between; border: 1px solid rgb(255 255 255 / .1); background: radial-gradient(120% 90% at 50% 118%, var(--lueur), color-mix(in srgb, var(--lueur) 35%, #0b0b0d) 48%, #0b0b0d 82%); }
.tb-points__grand { grid-column: 1 / -1; justify-items: center !important; }
.tb-points .tu-doux { font-size: 14px; }
.tb-points svg { display: block; max-width: 100%; height: 46cqh; fill: currentColor; }
.tb-points__grand svg { height: 42cqh; }
```

```js
// Chaque signe : 7 lignes, un bit par colonne.
const POINTS = { 0: [14, 17, 17, 17, 17, 17, 14], 1: [4, 12, 4, 4, 4, 4, 14], 2: [14, 17, 1, 2, 4, 8, 31], 3: [31, 2, 4, 2, 1, 17, 14], 4: [2, 6, 10, 18, 31, 2, 2], 5: [31, 16, 30, 1, 1, 17, 14], 6: [6, 8, 16, 30, 17, 17, 14], 7: [31, 1, 2, 4, 8, 8, 8], 8: [14, 17, 17, 14, 17, 17, 14], 9: [14, 17, 17, 15, 1, 2, 12], ':': [0, 0, 1, 0, 1, 0, 0], ',': [0, 0, 0, 0, 0, 1, 1], ' ': [0, 0, 0, 0, 0, 0, 0] };
function dessinerPoints(svg, texte, forme = 'rond') {
  let x = 0, dessin = '';
  for (const signe of texte) {
    const lignes = POINTS[signe], large = /[:, ]/.test(signe) ? 1 : 5;
    if (!lignes) continue;
    lignes.forEach((bits, y) => { for (let c = 0; c < large; c++) if (bits >> (large - 1 - c) & 1) dessin += forme === 'barre' ? `<rect x="${x + c + .02}" y="${y + .22}" width=".96" height=".56"/>` : `<rect x="${x + c + .1}" y="${y + .1}" width=".8" height=".8" rx="${forme === 'rond' ? .4 : .08}"/>`; });
    x += large + 1;
  }
  svg.setAttribute('viewBox', `0 0 ${Math.max(1, x - 1)} 7`);
  svg.innerHTML = dessin;
}
function initPoints(root = document) {
  root.querySelectorAll('.tb-points').forEach(p => {
    const formes = ['rond', 'carre', 'barre'], dessiner = () => p.querySelectorAll('[data-points]').forEach(s => dessinerPoints(s, s.dataset.points, p.dataset.forme));
    p.querySelector('button').addEventListener('click', () => { p.dataset.forme = formes[(formes.indexOf(p.dataset.forme) + 1) % 3]; dessiner(); });
    dessiner();
  });
}
```

**Pièges** : réservé aux chiffres et aux mots très courts, en grand : illisible sous 30 px de haut. Un lecteur d'écran ne lit pas des points : donner la valeur dans `aria-label`. Une lueur par tuile, venue du bas, et jamais autour du texte.
