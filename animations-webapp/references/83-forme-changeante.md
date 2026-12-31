# 83. Forme changeante

**Essayer** : regarde la forme gagner des côtés.

**Tags** : chargement

**Quand** : création d'image, mise en forme, génération de contenu.

**À dire à Claude** : « shape shift », un trait qui passe du triangle au cercle.

**Mouvement mesuré** : triangle, carré, pentagone, hexagone puis cercle, 0,65 s par forme, pendant qu'elle tourne. Un segment orange court le long du trait.

```html
<div class="ch" role="status" aria-label="Création en cours"><svg class="ch-forme" viewBox="-90 -85 180 170" aria-hidden="true"><path/><path class="b" pathLength="100"/></svg><p>Création en cours</p></div>
```

```css
.ch-forme { width: 210px; } .ch-forme path { fill: none; stroke: #17171a; stroke-width: 6; stroke-linejoin: round; } .ch-forme .b { stroke: #ff7a14; stroke-dasharray: 14 86; stroke-linecap: round; }
```

```js
function initForme(root = document) {
  root.querySelectorAll('.ch-forme').forEach(svg => {
    const [trait, orange] = svg.children, cotes = [3, 4, 5, 6, 60], n = 120;
    // Rayon d'un polygone régulier dans la direction a
    const rayon = (c, a) => { const s = 2 * Math.PI / c; return (c > 20 ? 58 : 66) * Math.cos(s / 2) / Math.cos(((a % s) + s) % s - s / 2); };
    let t = 0;
    const dessiner = () => {
      const e = t / .65 % cotes.length, i = e | 0, u = fxClamp((e - i - .45) / .55), k = u * u * (3 - 2 * u), suite = cotes[(i + 1) % cotes.length];
      const d = 'M' + Array.from({ length: n }, (_, j) => { const a = j / n * 2 * Math.PI, r = rayon(cotes[i], a) * (1 - k) + rayon(suite, a) * k; return `${(Math.cos(a) * r).toFixed(1)} ${(Math.sin(a) * r).toFixed(1)}`; }).join('L') + 'z';
      trait.setAttribute('d', d); orange.setAttribute('d', d);
      svg.style.setProperty('rotate', (t * 60 - 90) % 360 + 'deg'); orange.style.strokeDashoffset = -t * 62 % 100;
    };
    dessiner();
    if (!fxReduced()) fxLoop(svg.parentElement, dt => { t += dt; dessiner(); });
  });
}
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : à la fin, terminer sur le cercle et y dessiner la coche d'ANIM-11 : les deux s'enchaînent bien.
