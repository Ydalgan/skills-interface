# 100. Éventail

**Essayer** : touche le bouton pour changer de note.

**Tags** : graphique, tableau de bord

**Quand** : score, niveau de satisfaction, avancement global : une seule valeur sur cent.

**À dire à Claude** : « folding fan gauge », la jauge est un éventail qui s'ouvre.

**Mouvement mesuré** : les lames s'écartent ou se resserrent ensemble en 0,7 s, la dernière, foncée, marque la valeur.

```html
<figure class="gr gr-eventail" style="--fond: #ff8a50"><figcaption>Concentration<b></b></figcaption><button class="gr__suite" type="button">Semaine suivante ›</button><svg viewBox="0 0 256 150" role="img"></svg></figure>
```

```js
function initEventail(root = document) {
  const semaines = [72, 38, 91], mot = v => (v < 50 ? 'Faible' : v < 80 ? 'Bien' : 'Excellent');
  root.querySelectorAll('.gr-eventail').forEach(g => {
    const svg = g.querySelector('svg'), titre = g.querySelector('b');
    let s = 0;
    const part = (a, b, c) => { const p = (r, t) => `${(128 - Math.cos(t * Math.PI) * r).toFixed(1)} ${(126 - Math.sin(t * Math.PI) * r).toFixed(1)}`; return `<path d="M${p(38, a)}L${p(112, a)}A112 112 0 0 1 ${p(112, b)}L${p(38, b)}A38 38 0 0 0 ${p(38, a)}z" fill="${c}"/>`; };
    const dessiner = ([v]) => {
      const k = v / 100, n = 11;
      svg.innerHTML = part(0, 1, '#f26d2e') + Array.from({ length: n }, (_, i) => part(i / n * k, (i + 1) / n * k, i === n - 1 ? '#141a40' : i % 2 ? '#ffd9c4' : '#fff')).join('') + `<text x="128" y="124" text-anchor="middle" font-size="32" font-weight="700">${Math.round(v)}</text><text x="53" y="144" text-anchor="middle" font-size="12">0</text><text x="203" y="144" text-anchor="middle" font-size="12">100</text>`;
    };
    const montrer = ms => { titre.textContent = mot(semaines[s]); svg.setAttribute('aria-label', `${semaines[s]} sur 100`); fxVers(g, [semaines[s]], ms, dessiner); };
    g.querySelector('button').addEventListener('click', () => { s = (s + 1) % semaines.length; montrer(700); });
    montrer(0);
  });
}
```

**Pièges** : le mot « Faible » ou « Excellent » compte autant que le chiffre. Pour comparer plusieurs notes, des barres alignées sont plus claires.
