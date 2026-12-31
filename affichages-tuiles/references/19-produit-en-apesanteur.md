# 19. Produit en apesanteur

**Essayer** : bouge la souris ou le doigt sur l'image.

**Tags** : haut de page, image

**Quand** : précommande, édition limitée, parfum, soin, mode : l'ambiance compte autant que l'objet.

**À dire à Claude** : « floating product hero », l'objet flotte au milieu d'un décor qui vole.

**Reconnaître** : une seule couleur partout, du fond à l'objet. L'objet est au centre, penché, sans socle, entouré de pétales nets devant et flous derrière. Le nom, le prix et le bouton sont groupés en bas à droite, une vignette de matière en bas à gauche.

**Origine** : une vidéo sur les hauts de page qui sortent de l'ordinaire. Flacon, nom et code originaux ; la profondeur qui suit le pointeur est un ajout.

```html
<div class="tb tb-apesanteur">
  <header><b>Pivoine</b><span>Collection</span><span>Panier</span></header>
  <div class="tb-apesanteur__scene" aria-hidden="true"></div>
  <svg class="tb-apesanteur__objet" viewBox="0 0 120 170" role="img" aria-label="Flacon Aube rose"><defs><linearGradient id="ap-v" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0ee"/><stop offset=".45" stop-color="#ff9d9b"/><stop offset="1" stop-color="#c8344f"/></linearGradient><linearGradient id="ap-b" x1="0" x2="1"><stop stop-color="#8d1f38"/><stop offset=".4" stop-color="#e5667a"/><stop offset="1" stop-color="#6b1228"/></linearGradient></defs><rect x="42" y="6" width="36" height="36" rx="6" fill="url(#ap-b)"/><rect x="48" y="40" width="24" height="12" fill="#f8d2c9"/><rect x="12" y="50" width="96" height="112" rx="26" fill="url(#ap-v)"/><path d="M22 96q38-14 76 0v40a16 16 0 0 1-16 16H38a16 16 0 0 1-16-16z" fill="#e0475f" opacity=".55"/><path d="M24 74q2-14 14-15" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><text x="60" y="122" text-anchor="middle" font-size="15" font-weight="700" fill="#fff" letter-spacing="3">AUBE</text></svg>
  <figure><i></i><figcaption>Pétales de Grasse</figcaption></figure>
  <section><h2>Aube rose</h2><p><b>92 €</b><button type="button">Précommander</button></p></section>
</div>
```

```css
.tb-apesanteur { --x: 0; --y: 0; position: relative; display: block; padding: 0 16px; background: radial-gradient(circle at 50% 42%, #ffd9d2, #ff9fa0 62%, #f77e88); color: #4a0d1c; overflow: hidden; touch-action: pan-y; }
.tb-apesanteur header { position: relative; display: flex; align-items: center; gap: 18px; min-height: 46px; font-weight: 600; } .tb-apesanteur header b { margin-right: auto; font-size: 18px; }
.tb-apesanteur__scene { position: absolute; inset: 0; } .tb-apesanteur__scene i { position: absolute; width: var(--t); height: calc(var(--t) * .62); border-radius: 90% 10% 80% 20%; background: linear-gradient(120deg, #fff0ee, #f0506e); filter: blur(var(--f)); translate: calc(var(--x) * var(--p) * 1px) calc(var(--y) * var(--p) * 1px); animation: ap-vole var(--d) ease-in-out infinite alternate; transition: translate .4s ease-out; }
.tb-apesanteur__objet { position: absolute; left: 50%; top: 38px; height: min(68%, 330px); margin-left: -18%; rotate: 16deg; filter: drop-shadow(0 26px 22px #a11d3866); translate: calc(var(--x) * -10px) calc(var(--y) * -8px); transition: translate .4s ease-out; animation: ap-flotte 5s ease-in-out infinite alternate; }
.tb-apesanteur figure { position: absolute; left: 16px; bottom: 14px; width: 92px; font-size: 13px; font-weight: 600; line-height: 1.15; } .tb-apesanteur figure i { display: block; height: 58px; margin-bottom: 5px; border: 2px solid #fff; border-radius: 12px; background: repeating-radial-gradient(ellipse at 20% 120%, #ffd9d2 0 5px, #ef5f78 9px, #ff9fa0 15px); }
.tb-apesanteur section { position: absolute; right: 16px; bottom: 14px; display: grid; justify-items: end; gap: 6px; } .tb-apesanteur h2 { font-size: clamp(25px, 7cqw, 48px); font-weight: 800; letter-spacing: -.03em; line-height: 1; } .tb-apesanteur section p { display: flex; align-items: center; gap: 12px; } .tb-apesanteur section p b { font-size: 18px; } .tb-apesanteur section button { min-height: 46px; padding: 0 16px; border-radius: 12px; background: #fff; font-weight: 700; }
@keyframes ap-vole { from { transform: translateY(-8px) rotate(var(--r)); } to { transform: translateY(12px) rotate(calc(var(--r) + 40deg)); } } @keyframes ap-flotte { from { transform: translateY(-4px) rotate(-1.5deg); } to { transform: translateY(6px) rotate(2deg); } }
@media (prefers-reduced-motion: reduce) { .tb-apesanteur * { animation: none !important; transition: none !important; } }
```

```js
function initApesanteur(root = document) {
  const petales = [[8, 22, 30, 0], [24, 60, 18, 0], [70, 18, 26, 0], [86, 44, 34, 0], [33, 14, 16, 1], [64, 66, 20, 0], [93, 16, 60, 6], [-3, 62, 74, 7], [47, 82, 15, 1], [78, 76, 13, 1], [15, 44, 13, 2], [57, 8, 12, 2]]; // gauche %, haut %, taille, flou
  root.querySelectorAll('.tb-apesanteur').forEach(p => {
    p.querySelector('.tb-apesanteur__scene').innerHTML = petales.map(([x, y, t, f], i) => `<i style="left:${x}%;top:${y}%;--t:${t}px;--f:${f}px;--p:${t / 2.2};--r:${i * 53}deg;--d:${3 + i % 4}s"></i>`).join('');
    p.addEventListener('pointermove', e => { const r = p.getBoundingClientRect(); p.style.setProperty('--x', ((e.clientX - r.left) / r.width * 2 - 1).toFixed(2)); p.style.setProperty('--y', ((e.clientY - r.top) / r.height * 2 - 1).toFixed(2)); });
    p.addEventListener('pointerleave', () => { p.style.setProperty('--x', 0); p.style.setProperty('--y', 0); });
  });
}
```

```css demo
.stage:has(.tb-apesanteur) { container-type: inline-size; }
```

**Pièges** : pas plus d'une quinzaine d'éléments qui volent, et peu de flous, sinon les téléphones peinent. Le bouton reste immobile. La date de livraison d'une précommande doit être écrite.
