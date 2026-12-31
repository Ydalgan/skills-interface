# 72. Bilboquet

**Essayer** : regarde la boule tourner et retomber.

**Tags** : chargement, ludique

**Quand** : attente courte et répétée : icône d'onglet, bouton, envoi d'un message.

**À dire à Claude** : « cup and ball », le rond qui tourne devient un bilboquet.

**Mouvement mesuré** : la boule saute de la coupe, fait un tour complet au bout de son fil et retombe dedans ; la coupe accompagne le mouvement. 1,8 s par tour.

```html
<div class="ch" role="status" aria-label="Chargement"><svg class="ch-bilboquet" viewBox="0 0 200 200" aria-hidden="true"><path class="ch-bilboquet__fil" fill="none" stroke="#fff4de" stroke-width="3"/><circle class="ch-bilboquet__boule" r="16" fill="#1d2452"/><g class="ch-bilboquet__coupe" fill="none" stroke="#fff4de" stroke-width="12" stroke-linecap="round"><path d="M78 108a22 22 0 0 0 44 0M100 130v58"/></g></svg></div>
```

```css
.ch-bilboquet { width: 210px; overflow: visible; } .ch-bilboquet__coupe { transform-origin: 100px 188px; }
```

```js
function initBilboquet(root = document) {
  root.querySelectorAll('.ch-bilboquet').forEach(svg => {
    const fil = svg.querySelector('.ch-bilboquet__fil'), boule = svg.querySelector('.ch-bilboquet__boule'), coupe = svg.querySelector('.ch-bilboquet__coupe');
    let t = 0;
    const lisse = k => k * k * (3 - 2 * k);
    const dessiner = () => {
      const k = t % 1.8 / 1.8, attache = [100, 130];
      let x = 100, y = 104, mou = 26, angle = 0;
      if (k > .12) {
        const u = (k - .12) / .88, tour = lisse(u) * 2 * Math.PI, r = 26 + 44 * Math.sin(Math.min(1, u * 1.15) * Math.PI) ** .6;
        x = 100 + Math.sin(tour) * r; y = 130 - Math.cos(tour) * r; mou = Math.max(0, 26 - (r - 26) * .8); angle = -Math.sin(tour) * 9;
      } else y += Math.sin(k / .12 * Math.PI) * 5;
      coupe.style.rotate = angle + 'deg';
      boule.setAttribute('cx', x.toFixed(1)); boule.setAttribute('cy', y.toFixed(1));
      fil.setAttribute('d', `M${attache}Q${(x + 100) / 2 + mou} ${(y + 130) / 2 + mou} ${x.toFixed(1)} ${y.toFixed(1)}`);
    };
    dessiner();
    if (!fxReduced()) fxLoop(svg, dt => { t += dt; dessiner(); });
  });
}
```

```css demo
.stage { background: #ff8f1f; }
```

**Pièges** : sous 24 px on ne voit plus le fil : garder le rond simple pour les toutes petites tailles.
