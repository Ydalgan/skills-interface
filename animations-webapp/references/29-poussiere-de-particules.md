# 29. Poussière de particules

**Essayer** : passe le curseur ou le doigt sur le mot.

**Tags** : texte, ludique, haut de page

**Quand** : logo ou mot fort en haut d'une page d'accueil, étape spectaculaire d'une présentation.

**Mouvement mesuré** : la forme est faite de grains ; le curseur les souffle, ils s'éclaircissent en s'envolant, puis reviennent reformer l'objet en une à deux secondes. La vidéo annonce 150 000 particules sur un modèle 3D ; ici quelques milliers suffisent pour un mot.

```html
<canvas class="fx-dust" role="img" aria-label="Bonjour" data-text="Bonjour"></canvas>
```

```css
.fx-dust { display: block; width: min(340px, 100%); height: 220px; border-radius: 18px; background: linear-gradient(#c9d0dc, #8f9bb0); touch-action: pan-y; }
```

```js
function initDust(root = document) {
  root.querySelectorAll('.fx-dust').forEach(c => {
    const ctx = c.getContext('2d', { willReadFrequently: true });
    let w = 0, h = 0, grains = [], souris = null, calme = false;
    const semer = () => {
      w = c.width = c.clientWidth; h = c.height = c.clientHeight;
      if (!w) return;
      let corps = 120; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const police = () => { ctx.font = `800 ${corps}px system-ui, sans-serif`; };
      police(); corps = Math.min(corps, corps * w * .86 / ctx.measureText(c.dataset.text).width); police();
      ctx.fillText(c.dataset.text, w / 2, h / 2);
      const { data } = ctx.getImageData(0, 0, w, h); grains = [];
      for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) if (data[(y * w + x) * 4 + 3] > 128) grains.push({ x, y, ox: x, oy: y, vx: 0, vy: 0, k: 14 + Math.random() * 22, ton: 40 + Math.random() * 45 });
      dessiner();
    };
    const dessiner = () => {
      ctx.clearRect(0, 0, w, h);
      for (const g of grains) { const loin = Math.min(1, Math.hypot(g.x - g.ox, g.y - g.oy) / 40), t = g.ton + (255 - g.ton) * loin | 0; ctx.fillStyle = `rgb(${t} ${t + 4} ${t + 14})`; ctx.fillRect(g.x, g.y, 1.8, 1.8); }
    };
    new ResizeObserver(semer).observe(c);
    if (fxReduced()) return;
    c.addEventListener('pointermove', e => { const r = c.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; souris = { x, y, dx: souris ? x - souris.x : 0, dy: souris ? y - souris.y : 0 }; calme = false; });
    ['pointerleave', 'pointercancel'].forEach(t => c.addEventListener(t, () => { souris = null; }));
    fxLoop(c, dt => {
      if (calme) return;
      let bouge = 0; const frein = Math.exp(-dt * 4);
      for (const g of grains) {
        if (souris) {
          const dx = g.x - souris.x, dy = g.y - souris.y, d2 = dx * dx + dy * dy;
          if (d2 < 1600) { const d = Math.sqrt(d2) || 1, f = (1 - d / 40) * 2600 * dt; g.vx += dx / d * f + souris.dx * f * .06 * Math.random(); g.vy += dy / d * f + souris.dy * f * .06 * Math.random(); }
        }
        g.vx = (g.vx + (g.ox - g.x) * g.k * dt) * frein; g.vy = (g.vy + (g.oy - g.y) * g.k * dt) * frein;
        g.x += g.vx * dt; g.y += g.vy * dt; bouge += Math.abs(g.vx) + Math.abs(g.vy);
      }
      if (souris) souris.dx = souris.dy = 0;
      dessiner(); calme = !souris && bouge < grains.length * .05;
    });
  });
}
```

**Pièges** : le mot doit aussi exister en texte pour les moteurs de recherche et les lecteurs d'écran, ici par `aria-label`. Au-delà de 10 000 grains, passer à WebGL. La boucle s'arrête d'elle-même quand tout est revenu en place.
