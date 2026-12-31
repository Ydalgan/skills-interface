# 76. Champ magnétique

**Essayer** : passe la souris ou le doigt sur les aiguilles.

**Tags** : chargement, ludique

**Quand** : page d'accueil, attente d'un résultat de recherche ou de mise en relation.

**À dire à Claude** : « magnet field », des aiguilles suivent un aimant.

**Mouvement mesuré** : 49 aiguilles pointent toutes vers un aimant qui fait le tour de la grille en 3,5 s ; elles tournent avec un léger retard.

```html
<div class="ch-aimant" role="status" aria-label="Recherche en cours"><canvas width="420" height="420" aria-hidden="true"></canvas></div>
```

```css
.ch-aimant { width: 210px; } .ch-aimant canvas { display: block; width: 100%; touch-action: pan-y; }
```

```js
function initAimant(root = document) {
  root.querySelectorAll('.ch-aimant').forEach(el => {
    const toile = el.firstElementChild, c = toile.getContext('2d'), n = 7, angles = new Float32Array(n * n);
    let t = 0, main = null;
    const dessiner = dt => {
      t += dt;
      const a = t / 3.5 * 2 * Math.PI - 1.2, aimant = main ?? [210 + Math.cos(a) * 186, 210 + Math.sin(a) * 186];
      c.clearRect(0, 0, 420, 420);
      for (let i = 0; i < n * n; i++) {
        const x = 75 + i % n * 45, y = 75 + (i / n | 0) * 45, but = Math.atan2(aimant[1] - y, aimant[0] - x);
        angles[i] += Math.atan2(Math.sin(but - angles[i]), Math.cos(but - angles[i])) * (dt ? Math.min(1, dt * 9) : 1);
        c.save(); c.translate(x, y); c.rotate(angles[i]); // moitié orange vers l'aimant
        c.fillStyle = '#17171a'; c.beginPath(); c.moveTo(-15, 0); c.lineTo(0, -5); c.lineTo(0, 5); c.fill();
        c.fillStyle = '#ff7a14'; c.beginPath(); c.moveTo(15, 0); c.lineTo(0, -5); c.lineTo(0, 5); c.fill(); c.restore();
      }
      c.fillStyle = '#17171a'; c.beginPath(); c.arc(...aimant, 9, 0, 7); c.fill();
      c.strokeStyle = '#ff7a1488'; c.lineWidth = 2; for (const r of [16, 22]) { c.beginPath(); c.arc(...aimant, r, 0, 7); c.stroke(); }
    };
    toile.addEventListener('pointermove', e => { const r = toile.getBoundingClientRect(); main = [(e.clientX - r.left) / r.width * 420, (e.clientY - r.top) / r.height * 420]; if (fxReduced()) dessiner(0); });
    for (const nom of ['pointerleave', 'pointercancel']) toile.addEventListener(nom, () => { main = null; });
    dessiner(0);
    if (!fxReduced()) fxLoop(el, dessiner);
  });
}
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : suivre le doigt est un ajout, dans la vidéo l'aimant tourne seul. Un seul par page : la boucle redessine tout à chaque image, et s'arrête hors de l'écran.
