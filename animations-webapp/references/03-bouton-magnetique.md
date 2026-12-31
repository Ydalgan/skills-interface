# 03. Bouton magnétique

**Essayer** : approche la souris du bouton (sans effet au doigt).

**Tags** : bouton, ludique

**Quand** : un seul appel à l'action principal, sur une page d'accueil ou de présentation. À éviter dans les tableaux, formulaires et barres d'outils : une cible qui bouge ralentit le travail.

**Mouvement mesuré** : le bouton est attiré avant même que le curseur le touche. Le texte se déplace environ 1,7 fois plus que le bouton, ce qui crée la profondeur. Retour en ressort.

```html
<span class="fx-magnet">
  <button class="fx-magnet__btn fx-focus" type="button"><span class="fx-magnet__label">Découvrir</span></button>
</span>
```

```css
.fx-magnet { display: inline-block; padding: 36px; margin: -36px; } /* zone d'attraction, immobile */
.fx-magnet__btn { padding: 16px 32px; border: 0; border-radius: 99px; background: var(--fx-paper); color: var(--fx-ink); font: inherit; font-weight: 600; cursor: pointer; }
.fx-magnet__label { display: inline-block; }
```

```js
function initMagnet(root = document, { pull = .3, depth = .2, stiffness = 190, damping = 15 } = {}) {
  if (fxReduced() || !fxFinePointer()) return;
  root.querySelectorAll('.fx-magnet').forEach(zone => {
    const btn = zone.querySelector('.fx-magnet__btn'), label = zone.querySelector('.fx-magnet__label');
    let x = 0, y = 0, vx = 0, vy = 0, tx = 0, ty = 0, raf = 0, last = 0;
    const tick = now => {
      const dt = Math.min((now - last) / 1000, 1 / 30); last = now;
      vx += ((tx - x) * stiffness - vx * damping) * dt; x += vx * dt;
      vy += ((ty - y) * stiffness - vy * damping) * dt; y += vy * dt;
      const still = Math.hypot(tx - x, ty - y) < .001 && Math.hypot(vx, vy) < .01;
      if (still) { x = tx; y = ty; }
      btn.style.translate = `${x * pull}px ${y * pull}px`;
      label.style.translate = `${x * depth}px ${y * depth}px`;
      raf = still ? 0 : requestAnimationFrame(tick);
    };
    const wake = () => { if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); } };
    zone.addEventListener('pointermove', e => {
      const r = zone.getBoundingClientRect();
      tx = e.clientX - r.left - r.width / 2; ty = e.clientY - r.top - r.height / 2; wake();
    });
    zone.addEventListener('pointerleave', () => { tx = ty = 0; wake(); });
  });
}
```

**Pièges** : écouter la zone fixe, pas le bouton. Mesurer un élément qui bouge crée un tremblement. La boucle s'arrête au repos pour ne pas consommer de batterie. Vérifier que la zone ne recouvre pas un voisin cliquable.
