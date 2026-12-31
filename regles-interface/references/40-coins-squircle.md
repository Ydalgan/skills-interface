# 40. Coins squircle

**Essayer** : décoche la règle et suis le contour à l'endroit où la ligne droite devient courbe.

**Tags** : mise en page, carte

**Quand** : icône d'application, avatar, grande carte ou grand bouton, quand l'arrondi se voit bien.

**À dire à Claude** : « coins squircle, comme les icônes d'iPhone ».

**Règle** : un arrondi classique passe d'un coup de la ligne droite au cercle, et l'œil sent la cassure. Le squircle tourne en douceur sur toute la longueur. Il demande un rayon plus grand, environ une fois et demie, pour paraître aussi rond.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <div class="demo-icone"><div class="fx-squircle" data-classe="fx-squircle" style="--rayon: 66px"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v16M5 9c3 0 7 2 7 6 0-4 4-6 7-6"/></svg></div><i></i></div>
</div>
```

```css
.fx-squircle { border-radius: var(--rayon); corner-shape: squircle; }
@supports not (corner-shape: squircle) { .fx-squircle { border-radius: 0; clip-path: var(--fx-squircle, inset(0 round calc(var(--rayon) * .66))); } }
```

```js
// Pour les navigateurs sans corner-shape : le même contour, découpé.
function contourSquircle(l, h, rayon) {
  const r = Math.min(rayon, l / 2, h / 2), quart = Array.from({ length: 17 }, (_, i) => { const a = i / 16 * Math.PI / 2; return [Math.sqrt(Math.sin(a)), Math.sqrt(Math.cos(a))]; }), p = [];
  quart.forEach(([u, v]) => p.push([l - r + r * u, r - r * v]));
  [...quart].reverse().forEach(([u, v]) => p.push([l - r + r * u, h - r + r * v]));
  quart.forEach(([u, v]) => p.push([r - r * u, h - r + r * v]));
  [...quart].reverse().forEach(([u, v]) => p.push([r - r * u, r - r * v]));
  return `path("M${p.map(([x, y]) => `${x.toFixed(2)} ${y.toFixed(2)}`).join('L')}Z")`;
}
function initSquircles(root = document) {
  if (CSS.supports('corner-shape', 'squircle')) return;
  const suivi = new ResizeObserver(es => es.forEach(({ target: el }) => el.style.setProperty('--fx-squircle', contourSquircle(el.offsetWidth, el.offsetHeight, parseFloat(getComputedStyle(el).getPropertyValue('--rayon')) || 24))));
  root.querySelectorAll('.fx-squircle').forEach(el => suivi.observe(el));
}
```

```css demo
.demo-icone { position: relative; display: grid; place-items: center; height: 206px; border-radius: 16px; background: #eef1f6; } .demo-icone > * { grid-area: 1 / 1; width: 148px; height: 148px; } .demo-icone div { display: grid; place-items: center; background: linear-gradient(160deg, #3c86f2, #4a4fc4); } .demo-icone div:not(.fx-squircle) { border-radius: 42px; }
.demo-icone svg { width: 78px; fill: none; stroke: #fff; stroke-width: 1.8; stroke-linecap: round; } .demo-icone i { border: 1.5px dashed #e0218a; border-radius: 42px; pointer-events: none; }
```

**Pièges** : invisible sous 12 px de rayon : inutile sur un petit bouton. La découpe de secours coupe aussi l'ombre et le contour de focus : les mettre sur un élément parent. Pour des coins imbriqués, REGLE-03 passe d'abord. Ne pas livrer une icône d'application déjà découpée : l'iPhone le fait lui-même.
