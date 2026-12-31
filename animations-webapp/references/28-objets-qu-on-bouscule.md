# 28. Objets qu'on bouscule

**Essayer** : traverse les objets, puis clique au milieu.

**Tags** : ludique, haut de page

**Quand** : haut de page d'un site créatif, page d'attente, page 404. Purement décoratif.

**Mouvement mesuré** : les objets flottent serrés au centre, le curseur les repousse, ils se cognent, tournent et reviennent. Chaque clic change la couleur d'accent. La vidéo montre de la vraie 3D ; ici, la même physique en 2D, sans bibliothèque.

```html
<canvas class="fx-toss" aria-hidden="true"></canvas>
```

```css
.fx-toss { display: block; width: min(340px, 100%); height: 240px; border-radius: 18px; background: #14161c; cursor: pointer; touch-action: pan-y; }
```

```js
function initToss(root = document, accents = ['#ff3b3b', '#8b4dff', '#ffc928', '#5fd13a']) {
  root.querySelectorAll('.fx-toss').forEach(c => {
    const ctx = c.getContext('2d'), tons = ['#f1f1ee', '#4a4f5c', null];
    let w = 0, h = 0, accent = 0, souris = null;
    const corps = Array.from({ length: 20 }, (_, i) => ({ x: (i % 5 - 2) * 50, y: ((i / 5 | 0) - 1.5) * 50, vx: 0, vy: 0, a: i, va: 0, r: 20 + i % 3 * 5, ton: i % 3 }));
    new ResizeObserver(() => { const d = Math.min(devicePixelRatio, 2); w = c.clientWidth; h = c.clientHeight; c.width = w * d; c.height = h * d; ctx.setTransform(d, 0, 0, d, 0, 0); dessiner(); }).observe(c);
    const lire = e => { const r = c.getBoundingClientRect(); return { x: e.clientX - r.left - w / 2, y: e.clientY - r.top - h / 2 }; };
    c.addEventListener('pointermove', e => { souris = lire(e); });
    c.addEventListener('pointerleave', () => { souris = null; });
    c.addEventListener('pointerdown', e => {
      const p = lire(e); accent = (accent + 1) % accents.length;
      for (const b of corps) { const dx = b.x - p.x, dy = b.y - p.y, d = Math.hypot(dx, dy) || 1, f = 9000 / (d + 25); b.vx += dx / d * f; b.vy += dy / d * f; b.va += (dx > 0 ? 1 : -1) * f / 25; }
      if (fxReduced()) dessiner();
    });
    function avancer(dt) {
      for (const b of corps) {
        b.vx += -b.x * 5 * dt; b.vy += -b.y * 7 * dt;
        if (souris) { const dx = b.x - souris.x, dy = b.y - souris.y, d = Math.hypot(dx, dy) || 1; if (d < 60) { b.vx += dx / d * 1800 * dt; b.vy += dy / d * 1800 * dt; b.va += dx * dt * .8; } }
        const frein = Math.exp(-dt * 1.4); b.vx *= frein; b.vy *= frein; b.va *= frein;
        b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.va * dt;
      }
      for (let i = 0; i < corps.length; i++) for (let j = i + 1; j < corps.length; j++) {
        const a = corps[i], b = corps[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, trop = a.r + b.r - d;
        if (trop <= 0) continue;
        const nx = dx / d, ny = dy / d, v = (a.vx - b.vx) * nx + (a.vy - b.vy) * ny;
        a.x -= nx * trop / 2; a.y -= ny * trop / 2; b.x += nx * trop / 2; b.y += ny * trop / 2;
        if (v > 0) { a.vx -= nx * v * .8; a.vy -= ny * v * .8; b.vx += nx * v * .8; b.vy += ny * v * .8; a.va -= v * .006; b.va += v * .006; }
      }
    }
    function dessiner() {
      ctx.clearRect(0, 0, w, h); ctx.lineCap = 'round';
      for (const b of corps) {
        ctx.save(); ctx.translate(w / 2 + b.x, h / 2 + b.y); ctx.rotate(b.a);
        for (const [couleur, e, o] of [['#0006', b.r * .8, 3], [tons[b.ton] ?? accents[accent], b.r * .72, 0], ['#ffffff38', b.r * .18, -b.r * .16]]) {
          ctx.strokeStyle = couleur; ctx.lineWidth = e; const l = b.r * .72;
          ctx.beginPath(); ctx.moveTo(-l, o); ctx.lineTo(l, o); ctx.moveTo(o, -l); ctx.lineTo(o, l); ctx.stroke();
        }
        ctx.restore();
      }
    }
    if (!fxReduced()) fxLoop(c, dt => { avancer(dt); dessiner(); });
  });
}
```

**Pièges** : décor seulement, donc `aria-hidden` et aucun texte important dessus sans fond. Vingt à trente objets suffisent. Pour la vraie 3D : Three.js et Rapier, à charger après le contenu de la page.
