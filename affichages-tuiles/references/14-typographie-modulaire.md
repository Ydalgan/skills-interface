# 14. Typographie modulaire

**Essayer** : écris ton mot, puis change de module.

**Tags** : texte, haut de page

**Quand** : logo, titre court, affiche, pochette, page d'un événement ou d'un studio. Un mot devient l'image de la page.

**Reconnaître** : des lettres construites comme un jeu de cubes, toutes sur la même grille, que l'on laisse parfois visible. Un seul module répété fait toute la lettre : bloc arrondi, pixel, rayure ou point. Noir sur blanc, très grand, très serré.

**À dire à Claude** : « une typographie modulaire ». Pas « du texte pixelisé » : on obtiendrait une police de vieux jeu vidéo. Préciser le module voulu et la grille, ici 5 cases sur 7.

**Origine** : une vidéo sur le nom des styles, avec deux autres : rébus (AFFICHAGE-12) et glassmorphism (AFFICHAGE-06 et 13). Dessin des lettres et code originaux. Pour des chiffres lumineux sur fond noir, voir AFFICHAGE-11.

```html
<div class="tb tb-modulaire">
  <svg class="tb-modulaire__mot" role="img"></svg>
  <div class="tb-modulaire__reglages"><input type="text" value="Forme" maxlength="7" aria-label="Mot à dessiner" autocomplete="off" spellcheck="false">
    <div role="group" aria-label="Module"><button type="button" data-module="bloc" aria-pressed="true">Bloc</button><button type="button" data-module="pixel" aria-pressed="false">Pixel</button><button type="button" data-module="rayure" aria-pressed="false">Rayure</button><button type="button" data-module="point" aria-pressed="false">Point</button></div></div>
</div>
```

```css
.tb-modulaire { --page: #f6f6f3; --encre: #111; grid-template: minmax(0, 1fr) auto / minmax(0, 1fr); gap: 12px; padding: 16px; }
.tb-modulaire__mot { width: 100%; height: 100%; min-height: 0; color: var(--encre); }
.tb-modulaire__reglages { display: grid; gap: 8px; width: 100%; max-width: 420px; }
.tb-modulaire input { width: 100%; height: 44px; padding: 0 12px; border: 1.5px solid var(--encre); border-radius: 0; background: #fff; color: var(--encre); font: inherit; font-size: 16px; }
.tb-modulaire [role=group] { display: grid; grid-template-columns: repeat(4, 1fr); border: 1.5px solid var(--encre); }
.tb-modulaire [role=group] button { min-height: 44px; color: var(--encre); font-size: 14px; font-weight: 600; text-align: center; }
.tb-modulaire [role=group] button[aria-pressed=true] { background: var(--encre); color: #fff; }
```

```js
// Chaque signe : 7 lignes de 5 cases, un bit par case.
const MODULES = { A: [31, 17, 17, 31, 17, 17, 17], B: [30, 18, 18, 31, 17, 17, 31], C: [31, 16, 16, 16, 16, 16, 31], D: [30, 19, 17, 17, 17, 19, 30], E: [31, 16, 16, 30, 16, 16, 31], F: [31, 16, 16, 30, 16, 16, 16], G: [31, 16, 16, 23, 17, 17, 31], H: [17, 17, 17, 31, 17, 17, 17], I: [31, 4, 4, 4, 4, 4, 31], J: [1, 1, 1, 1, 1, 17, 31], K: [17, 17, 19, 30, 19, 17, 17], L: [16, 16, 16, 16, 16, 16, 31], M: [17, 27, 31, 21, 17, 17, 17], N: [17, 25, 29, 23, 19, 17, 17], O: [31, 17, 17, 17, 17, 17, 31], P: [31, 17, 17, 31, 16, 16, 16], Q: [31, 17, 17, 17, 17, 31, 3], R: [31, 17, 17, 31, 22, 19, 17], S: [31, 16, 16, 31, 1, 1, 31], T: [31, 4, 4, 4, 4, 4, 4], U: [17, 17, 17, 17, 17, 17, 31], V: [17, 17, 17, 17, 27, 14, 4], W: [17, 17, 17, 21, 21, 31, 27], X: [17, 27, 14, 4, 14, 27, 17], Y: [17, 17, 27, 14, 4, 4, 4], Z: [31, 1, 3, 14, 24, 16, 31], 0: [31, 17, 19, 21, 25, 17, 31], 1: [12, 4, 4, 4, 4, 4, 31], 2: [31, 1, 1, 31, 16, 16, 31], 3: [31, 1, 1, 15, 1, 1, 31], 4: [17, 17, 17, 31, 1, 1, 1], 5: [31, 16, 16, 31, 1, 1, 31], 6: [31, 16, 16, 31, 17, 17, 31], 7: [31, 1, 1, 1, 1, 1, 1], 8: [31, 17, 17, 31, 17, 17, 31], 9: [31, 17, 17, 31, 1, 1, 31], ' ': [0, 0, 0, 0, 0, 0, 0] };
// Bloc : seuls les coins libres s'arrondissent, les cases voisines se soudent.
function caseArrondie(x, y, plein) {
  const coins = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([h, v]) => !plein(x + h, y) && !plein(x, y + v) && !plein(x + h, y + v));
  const r = coins.filter(Boolean).length === 1 ? .9 : .5, [a, b, c, d] = coins.map(libre => (libre ? r : 0));
  return `M${x + a} ${y}H${x + 1 - b}a${b} ${b} 0 0 1 ${b} ${b}V${y + 1 - c}a${c} ${c} 0 0 1 ${-c} ${c}H${x + d}a${d} ${d} 0 0 1 ${-d} ${-d}V${y + a}a${a} ${a} 0 0 1 ${a} ${-a}z`;
}
function dessinerModules(svg, mot, module = 'bloc') {
  const signes = [...mot.normalize('NFD').toUpperCase()].filter(s => MODULES[s]), large = Math.max(5, signes.length * 6 - 1);
  const plein = (x, y) => { const s = MODULES[signes[Math.floor(x / 6)]], c = x % 6; return x >= 0 && c < 5 && !!s && y >= 0 && y < 7 && !!(s[y] >> (4 - c) & 1); };
  let d = '';
  for (let y = 0; y < 7; y++) for (let x = 0; x < large; x++) if (plein(x, y)) {
    if (module === 'bloc') d += caseArrondie(x, y, plein);
    else if (module === 'pixel') for (const [h, v] of [[0, 0], [.5, 0], [0, .5], [.5, .5]]) d += `M${x + h + .06} ${y + v + .06}h.38v.38h-.38z`;
    else if (module === 'rayure') d += `M${x} ${y + .5}L${x + .5} ${y}H${x + 1}L${x} ${y + 1}zM${x + .5} ${y + 1}L${x + 1} ${y + .5}V${y + 1}z`;
    else { const r = .32 + .18 * (y / 6); d += `M${x + .5 - r} ${y + .5}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0z`; } // de plus en plus gros vers le bas
  }
  let grille = '';
  for (let x = 0; x <= large; x++) grille += `M${x} 0V7`;
  for (let y = 0; y <= 7; y++) grille += `M0 ${y}H${large}`;
  svg.setAttribute('viewBox', `-.1 -.1 ${large + .2} 7.2`);
  svg.setAttribute('aria-label', mot);
  svg.innerHTML = `<path d="${grille}" fill="none" stroke="currentColor" stroke-opacity=".22" stroke-width=".03"/><path d="${d}" fill="currentColor"/>`;
}
function initModulaire(root = document) {
  root.querySelectorAll('.tb-modulaire').forEach(p => {
    const svg = p.querySelector('svg'), champ = p.querySelector('input'), boutons = [...p.querySelectorAll('[data-module]')];
    const dessiner = () => dessinerModules(svg, champ.value, p.querySelector('[aria-pressed=true]').dataset.module);
    champ.addEventListener('input', dessiner);
    boutons.forEach(b => b.addEventListener('click', () => { boutons.forEach(x => x.setAttribute('aria-pressed', x === b)); dessiner(); }));
    dessiner();
  });
}
```

**Pièges** : un à trois mots courts, en très grand ; le reste du texte garde une police normale. Les accents disparaissent dans ce dessin : les ajouter à la main pour un vrai logo. S et 5 se ressemblent sur une grille aussi petite. Donner le mot dans `aria-label`, sinon il n'existe pas pour un lecteur d'écran.
