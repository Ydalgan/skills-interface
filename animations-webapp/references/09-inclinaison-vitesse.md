# 09. Inclinaison selon la vitesse

**Essayer** : balaie l'image à la souris (étiquette fixe au doigt).

**Tags** : image, 3D

**Quand** : galerie, portfolio, carte image cliquable. Décoratif : à éviter dans un outil de travail.

**Mouvement mesuré** : une étiquette suit le curseur avec du retard, juste en dessous. Elle penche dans le sens du déplacement, d'autant plus que le geste est rapide (jusqu'à 35° environ), et se redresse à l'arrêt avec un léger balancement.

```html
<a class="fx-tilt fx-focus" href="#explorer" aria-label="Explorer la vallée">
  <span class="fx-tilt__media"></span>
  <span class="fx-tilt__tag" aria-hidden="true">Explorer</span>
</a>
```

```css
.fx-tilt { position: relative; display: block; width: min(300px, 100%); aspect-ratio: 16 / 10; border-radius: 14px; color: inherit; }
.fx-tilt__media { position: absolute; inset: 0; border-radius: inherit; background: center / cover linear-gradient(150deg, #5d8f86, #c8d8cc 40%, #2b5a3b 70%, #12301e); }
.fx-tilt__tag { position: absolute; left: 50%; bottom: 14px; translate: -50% 0; padding: 10px 20px; border-radius: 99px; background: var(--fx-ink); color: #fff; font-size: 14px; font-weight: 600; white-space: nowrap; pointer-events: none; }
.fx-tilt.is-live .fx-tilt__tag { left: 0; top: 0; bottom: auto; translate: none; opacity: 0; transition: opacity .2s; }
.fx-tilt.is-live.is-over .fx-tilt__tag, .fx-tilt.is-live:focus-visible .fx-tilt__tag { opacity: 1; }
```

```js
function initTilt(root = document, { max = 35, offsetY = 38 } = {}) {
  if (fxReduced() || !fxFinePointer()) return; // l'étiquette reste fixe en bas de l'image
  root.querySelectorAll('.fx-tilt').forEach(card => {
    const tag = card.querySelector('.fx-tilt__tag');
    card.classList.add('is-live');
    let tx = card.offsetWidth / 2, ty = card.offsetHeight / 2, x = tx, y = ty, a = 0, va = 0, raf = 0, last = 0;
    const draw = () => { tag.style.transform = `translate(${x}px, ${y}px) translate(-50%, -50%) rotate(${a}deg)`; };
    const tick = now => {
      const dt = Math.min((now - last) / 1000, 1 / 30); last = now;
      if (dt > 0) {
        const k = 1 - Math.exp(-11 * dt), dx = (tx - x) * k; // indépendant du 60 ou 120 Hz
        x += dx; y += (ty - y) * k;
        const aim = Math.max(-max, Math.min(max, dx / dt * .05)); // vitesse en px/s
        va += ((aim - a) * 260 - va * 20) * dt; a += va * dt;
      }
      draw();
      const still = Math.abs(tx - x) + Math.abs(ty - y) < .1 && Math.abs(a) + Math.abs(va) < .1;
      raf = still ? 0 : requestAnimationFrame(tick);
    };
    const wake = () => { if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); } };
    const aimAt = e => { const r = card.getBoundingClientRect(); tx = e.clientX - r.left; ty = e.clientY - r.top + offsetY; };
    card.addEventListener('pointerenter', e => { aimAt(e); if (!card.classList.contains('is-over')) { x = tx; y = ty; } card.classList.add('is-over'); wake(); });
    card.addEventListener('pointermove', e => { aimAt(e); wake(); });
    card.addEventListener('pointerleave', () => card.classList.remove('is-over'));
    draw();
  });
}
```

**Pièges** : garder le vrai curseur visible. L'étiquette est décorative (`aria-hidden`), donc le lien porte lui-même son nom. Ne pas mettre `overflow: hidden` sur la carte : l'étiquette déborde.
