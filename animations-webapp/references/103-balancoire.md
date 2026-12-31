# 103. Balançoire A/B

**Essayer** : touche le bouton pour avancer dans le test.

**Tags** : graphique, tableau de bord

**Quand** : test de deux versions, vote, comparaison de deux offres.

**À dire à Claude** : « A/B seesaw », la balance penche du côté de celle qui gagne.

**Mouvement mesuré** : les blocs grandissent selon leur résultat et la planche bascule du côté le plus lourd en 0,8 s, avec un léger rebond.

```html
<figure class="gr gr-bascule" style="--fond: #f6f1ea"><figcaption>Test A/B<b></b></figcaption><button class="gr__suite" type="button"></button><svg viewBox="0 0 256 170" role="img"></svg></figure>
```

```css
.gr-bascule__tout { transform-origin: 128px 138px; transition: rotate .8s linear(0, .2, .6, .95, 1.12, 1.1, 1.02, .97, .99, 1); } @media (prefers-reduced-motion: reduce) { .gr-bascule__tout { transition: none; } }
```

```js
function initBascule(root = document) {
  const etapes = [['Jour 3', 6.1, 4.4], ['Jour 7', 5, 5.4], ['Jour 14', 4.2, 5.8]], fr = v => v.toFixed(1).replace('.', ',') + ' %';
  root.querySelectorAll('.gr-bascule').forEach(g => {
    const svg = g.querySelector('svg'), b = g.querySelector('button'), titre = g.querySelector('b');
    svg.innerHTML = '<path d="M128 138l20 32h-40z" fill="#141a40"/><g class="gr-bascule__tout"><rect x="16" y="133" width="224" height="7" rx="3.5" fill="#141a40"/><g class="blocs"></g></g>';
    const tout = svg.querySelector('.gr-bascule__tout'), blocs = svg.querySelector('.blocs');
    let e = 0;
    const dessiner = v => { blocs.innerHTML = [['A', 30, '#3b66ff', '#fff'], ['B', 164, '#ff8a50', '#141a40']].map(([nom, x, c, t], i) => { const h = v[i] * 15; return `<rect x="${x}" y="${133 - h}" width="62" height="${h}" rx="7" fill="${c}"/><g style="--encre:${t};color:${t}" text-anchor="middle" font-weight="700"><text x="${x + 31}" y="${133 - h + 22}" font-size="15">${fr(v[i])}</text><text x="${x + 31}" y="124" font-size="14">${nom}</text></g>`; }).join(''); };
    const montrer = ms => {
      const [jour, x, y] = etapes[e];
      titre.textContent = Math.abs(x - y) < .5 ? 'Presque à égalité' : `${x > y ? 'A' : 'B'} est devant`;
      b.textContent = jour + ' ›'; tout.style.rotate = fxClamp((y - x) * 5, -10, 10) + 'deg'; svg.setAttribute('aria-label', `A ${fr(x)}, B ${fr(y)}`);
      fxVers(g, [x, y], ms, dessiner);
    };
    b.addEventListener('click', () => { e = (e + 1) % etapes.length; montrer(600); });
    montrer(0);
  });
}
```

**Pièges** : une balance qui penche fait croire à un résultat sûr. Tant qu'il y a peu de mesures, l'écrire (« trop tôt pour conclure »).
