# 99. Points qui se regroupent

**Essayer** : touche le bouton pour regrouper les points autrement.

**Tags** : graphique, tableau de bord

**Quand** : membres, clients, réponses à un sondage : de 20 à 100 unités, un point chacune.

**À dire à Claude** : « dot regroup », les mêmes points en nuage, en colonnes, puis en demi-cercle.

**Mouvement mesuré** : chaque point part à son propre moment, sur 0,3 s d'écart, et rejoint sa place en 0,6 s. Aucun n'apparaît ni ne disparaît.

```html
<figure class="gr gr-points" style="--fond: #d9d8ff"><figcaption>Membres<b>60</b></figcaption><button class="gr__suite" type="button"></button><svg viewBox="0 0 256 170" role="img" aria-label="30 gratuits, 18 pro, 12 équipe"></svg></figure>
```

```css
.gr-points circle { transition: translate .6s cubic-bezier(.4, 0, .2, 1) calc(var(--d) * .3s); } .gr-points g { transition: opacity .25s; } @media (prefers-reduced-motion: reduce) { .gr-points circle { transition: none; } }
```

```js
function initPoints(root = document) {
  const groupes = [['Gratuit', 30, '#3b66ff'], ['Pro', 18, '#ff7a3d'], ['Équipe', 12, '#141a40']], total = 60;
  const qui = groupes.flatMap(([, n], g) => Array(n).fill(g));
  const nuage = qui.map((_, i) => { const k = i * 37 % total, a = k * 2.4, r = 9.5 * Math.sqrt(k + .5); return [128 + Math.cos(a) * r, 82 + Math.sin(a) * r]; });
  const rangs = [0, 0, 0], colonnes = qui.map(g => { const k = rangs[g]++; return [32 + g * 84 + k % 3 * 13, 140 - (k / 3 | 0) * 11.8]; });
  const demi = [[52, 10], [66, 13], [80, 17], [94, 20]].flatMap(([r, n]) => Array.from({ length: n }, (_, i) => [i / (n - 1), r])).sort((a, b) => a[0] - b[0]).map(([a, r]) => [128 - Math.cos(a * Math.PI) * r, 124 - Math.sin(a * Math.PI) * r]);
  const vues = [['Ensemble', nuage], ['Par offre', colonnes], ['En part', demi]];
  root.querySelectorAll('.gr-points').forEach(g => {
    const svg = g.querySelector('svg'), b = g.querySelector('button');
    svg.innerHTML = qui.map((q, i) => `<circle r="5.2" fill="${groupes[q][2]}" style="--d:${(i * 37 % total / total).toFixed(2)}"/>`).join('')
      + [1, 2].map(v => `<g text-anchor="middle" font-size="12.5">${groupes.map(([nom, n], i) => { const x = v === 1 ? 45 + i * 84 : 40 + i * 88; return `<text x="${x}" y="164">${nom}</text><text x="${x}" y="${v === 1 ? 140 - Math.ceil(n / 3) * 11.8 : 149}" font-weight="700" font-size="14">${v === 1 ? n : n / total * 100 + ' %'}</text>`; }).join('')}</g>`).join('');
    const points = svg.querySelectorAll('circle'), textes = svg.querySelectorAll('g');
    let v = 0;
    const montrer = () => { points.forEach((p, i) => { p.style.translate = vues[v][1][i].map(n => n.toFixed(1) + 'px').join(' '); }); textes.forEach((t, i) => { t.style.opacity = +(i + 1 === v); }); b.textContent = vues[v][0] + ' ›'; };
    b.addEventListener('click', () => { v = (v + 1) % 3; montrer(); });
    montrer();
  });
}
```

**Pièges** : un point = une unité, le dire quelque part. Au-delà de 100, un point vaut dix personnes et il faut l'écrire.
