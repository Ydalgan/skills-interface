# 25. Verre liquide

**Essayer** : fais glisser la pastille de verre sur le motif.

**Tags** : verre, bouton, image

**Quand** : commande posée sur une photo, une vidéo ou une carte : lecture, zoom, retour. Sur un fond uni, l'effet ne se voit pas et n'apporte rien.

**Mouvement observé** : le fond reste visible à travers le bouton et se courbe près des bords, un reflet clair souligne le contour. À l'appui, le verre se resserre légèrement. La déformation est recalculée ici, la vidéo ne montre pas son code.

```html
<div class="fx-glass-scene"><button class="fx-glass" type="button" aria-label="Lecture"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg></button></div>
```

```css
.fx-glass { position: relative; display: grid; place-items: center; width: 116px; height: 84px; padding: 0; border: 0; border-radius: 42px; background: #ffffff1f; color: #fff; cursor: pointer; touch-action: none; -webkit-backdrop-filter: blur(5px) saturate(1.5); backdrop-filter: blur(5px) saturate(1.5); box-shadow: inset 0 0 0 1px #ffffff59, inset 2px 3px 4px -2px #fff, inset -2px -3px 5px -3px #ffffffb3, 0 10px 30px #0004; transition: scale .25s var(--fx-spring); }
.fx-glass:active { scale: .94; }
.fx-glass:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
.fx-glass svg { width: 34px; fill: currentColor; filter: drop-shadow(0 1px 3px #0009); }
@media (prefers-reduced-transparency: reduce) { .fx-glass { background: #17323acc; } }
```

```css demo
.fx-glass-scene { display: grid; place-items: center; width: min(320px, 100%); height: 240px; overflow: hidden; border-radius: 18px; background: repeating-linear-gradient(115deg, #0b5f63 0 16px, #1c9a94 16px 30px, #e9f4ec 30px 36px, #0f7a7c 36px 58px); }
```

```js
function initGlass(root = document) {
  // Seul Chromium sait déformer un fond avec un filtre SVG ; ailleurs, le verre dépoli du CSS reste.
  const deforme = /Chrome\//.test(navigator.userAgent) && !matchMedia('(prefers-reduced-transparency: reduce)').matches;
  root.querySelectorAll('.fx-glass').forEach((el, n) => {
    if (!deforme) return;
    const w = el.offsetWidth, h = el.offsetHeight, r = Math.min(parseFloat(getComputedStyle(el).borderRadius), h / 2), bord = Math.min(24, r);
    const toile = Object.assign(document.createElement('canvas'), { width: w, height: h }), ctx = toile.getContext('2d'), img = ctx.createImageData(w, h);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const px = x + .5 - w / 2, py = y + .5 - h / 2, qx = Math.abs(px) - (w / 2 - r), qy = Math.abs(py) - (h / 2 - r);
      const ax = Math.max(qx, 0), ay = Math.max(qy, 0), l = Math.hypot(ax, ay), dist = l + Math.min(Math.max(qx, qy), 0) - r; // négatif à l'intérieur
      const f = fxClamp(1 + dist / bord) ** 2, nx = l ? ax / l * Math.sign(px) : qx > qy ? Math.sign(px) : 0, ny = l ? ay / l * Math.sign(py) : qx > qy ? 0 : Math.sign(py);
      img.data.set([128 - nx * f * 127, 128 - ny * f * 127, 128, 255], (y * w + x) * 4);
    }
    ctx.putImageData(img, 0, 0);
    el.insertAdjacentHTML('beforeend', `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="fx-verre-${n}" x="0" y="0" width="${w}" height="${h}" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feImage href="${toile.toDataURL()}" width="${w}" height="${h}" result="carte"/><feDisplacementMap in="SourceGraphic" in2="carte" scale="60" xChannelSelector="R" yChannelSelector="G"/></filter></svg>`);
    el.style.backdropFilter = `url(#fx-verre-${n}) blur(1px) saturate(1.4)`;
  });
}
```

```js demo
(() => {
  const el = document.querySelector('.fx-glass'); let d = null, x = 0, y = 0;
  el.addEventListener('pointerdown', e => { el.setPointerCapture(e.pointerId); d = [e.clientX - x, e.clientY - y]; });
  el.addEventListener('pointermove', e => { if (!d) return; x = fxClamp(e.clientX - d[0], -90, 90); y = fxClamp(e.clientY - d[1], -70, 70); el.style.translate = `${x}px ${y}px`; });
  ['pointerup', 'pointercancel'].forEach(t => el.addEventListener(t, () => { d = null; }));
})();
```

**Pièges** : l'icône doit rester lisible sur les zones claires et sombres de l'image : garder son ombre. Recalculer la carte si le bouton change de taille. Deux ou trois verres par écran au plus, car le navigateur redessine ce qu'il y a derrière à chaque image.
