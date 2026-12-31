# 97. Radar cadran

**Essayer** : touche « Suivant » pour amener chaque critère en haut.

**Tags** : graphique, tableau de bord

**Quand** : note sur cinq à huit critères : audit, évaluation, comparaison d'offres.

**À dire à Claude** : « radar dial », le radar tourne comme un cadran et place le critère choisi en haut.

**Mouvement mesuré** : rotation d'un cran en 0,6 s ; le nom du critère passe dans une pastille sombre et la note change.

```html
<figure class="gr gr-radar" style="--fond: #ffc531"><figcaption>Note du site<b></b></figcaption><button class="gr__suite" type="button">Suivant ›</button><svg viewBox="0 0 256 186" role="img"></svg></figure>
```

```css
.gr-radar svg { margin-top: -16px; }
```

```js
function initRadar(root = document) {
  const notes = [['Design', 94], ['Accès', 71], ['Vitesse', 88], ['Textes', 62], ['Mobile', 76], ['Sécurité', 83]];
  root.querySelectorAll('.gr-radar').forEach(g => {
    const svg = g.querySelector('svg'), valeur = g.querySelector('b'), n = notes.length;
    let choix = 0;
    svg.setAttribute('aria-label', notes.map(([a, b]) => `${a} ${b}`).join(', '));
    const dessiner = ([r]) => {
      const p = (i, d) => { const a = (i - r) / n * 2 * Math.PI - Math.PI / 2; return [128 + Math.cos(a) * d, 104 + Math.sin(a) * d]; };
      const lie = d => notes.map((_, i) => p(i, d(i)).map(v => v.toFixed(1)).join(' ')).join('L');
      const pts = lie(i => notes[i][1] * .62);
      svg.innerHTML = `<path d="M${lie(() => 62)}z" fill="none" stroke="#141a4055"/><path d="M${pts}z" fill="#3b66ff"/>${notes.map((_, i) => `<path d="M128 104L${p(i, 62).join(' ')}" stroke="#141a4040"/>`).join('')}${notes.map(([, v], i) => { const [x, y] = p(i, v * .62); return `<circle cx="${x}" cy="${y}" r="4" fill="#fff"/>`; }).join('')}
        ${notes.map(([nom], i) => { const e = Math.abs(((i - r) % n + n + n / 2) % n - n / 2), k = fxClamp(1 - e * 2), [x, y] = p(i, 79), w = nom.length * 7.5 + 18; return `<rect x="${x - w / 2}" y="${y - 12}" width="${w}" height="22" rx="11" fill="#141a40" opacity="${k}"/><text x="${x}" y="${y + 3.5}" text-anchor="middle" font-size="12.5" font-weight="600" style="fill:${k > .5 ? '#fff' : '#141a40'}">${nom}</text>`; }).join('')}`;
    };
    const montrer = () => { valeur.textContent = notes[(choix % n + n) % n][1]; };
    g.querySelector('button').addEventListener('click', () => { choix++; montrer(); fxVers(g, [choix], 600, dessiner); });
    montrer(); fxVers(g, [0], 0, dessiner);
  });
}
```

**Pièges** : la surface d'un radar change avec l'ordre des critères : garder toujours le même ordre, et lire la note plutôt que l'aire.
