# 78. Taquin

**Essayer** : regarde les pièces glisser.

**Tags** : chargement, ludique

**Quand** : organisation, tri, rangement, mise en page automatique.

**À dire à Claude** : « slide puzzle », un petit taquin qui se résout sans fin.

**Mouvement mesuré** : une pièce à la fois glisse dans le trou, 0,22 s puis une courte pause. La pièce orange voyage dans la grille.

```html
<div class="ch" role="status" aria-label="Rangement en cours"><div class="ch-taquin" aria-hidden="true"></div><p>Rangement en cours</p></div>
```

```css
.ch-taquin { position: relative; width: 156px; height: 156px; margin: 0 auto 14px; border-radius: 20px; background: #e2e0da; }
.ch-taquin i { position: absolute; top: 9px; left: 9px; width: 42px; height: 42px; border-radius: 11px; background: radial-gradient(circle, #bbb 1.5px, #fff 2.5px); box-shadow: 0 1px 3px #0002; translate: calc(var(--x) * 48px) calc(var(--y) * 48px); transition: translate .22s cubic-bezier(.4, 0, .2, 1); } .ch-taquin i:first-child { background: radial-gradient(circle, #fff 1.5px, #ff7a14 2.5px); }
```

```js
function initTaquin(root = document) {
  root.querySelectorAll('.ch-taquin').forEach(el => {
    const cases = [0, 1, 2, 3, 4, 5, 6, 7], poser = (p, k) => { p.style.setProperty('--x', k % 3); p.style.setProperty('--y', k / 3 | 0); };
    const pieces = cases.map(k => { const p = document.createElement('i'); poser(p, k); el.append(p); return p; });
    let trou = 8, avant = -1, attente = 0;
    if (fxReduced()) return;
    fxLoop(el, dt => {
      if ((attente += dt) < .34) return;
      attente = 0;
      const x = trou % 3, y = trou / 3 | 0;
      const voisins = [x > 0 && trou - 1, x < 2 && trou + 1, y > 0 && trou - 3, y < 2 && trou + 3].filter(v => v !== false && v !== avant);
      const de = voisins.find(v => cases.indexOf(v) === 0) ?? voisins[Math.random() * voisins.length | 0]; // l'orange passe en premier
      const k = cases.indexOf(de);
      cases[k] = trou; poser(pieces[k], trou); avant = trou; trou = de;
    });
  });
}
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : les pièces bougent au hasard et ne se rangent jamais vraiment : ne pas laisser croire à un avancement.
