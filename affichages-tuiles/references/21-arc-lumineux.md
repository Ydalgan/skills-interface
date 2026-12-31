# 21. Arc lumineux

**Essayer** : regarde l'arc respirer, puis déplace la souris ou le doigt.

**Tags** : haut de page, texte

**Quand** : lancement, événement, jeu, page d'attente : un nom court et une phrase.

**À dire à Claude** : « glowing arc hero », un grand arc de lumière que le nom traverse.

**Reconnaître** : fond noir, un seul arc énorme qui descend du haut de l'écran, blanc au cœur et bleu électrique autour. Le nom, très large et très espacé, le croise en son milieu. Dessous, une phrase et deux boutons, tout petits à côté.

**Origine** : une vidéo sur les hauts de page qui sortent de l'ordinaire. Nom, texte et code originaux ; la lumière qui suit le pointeur est un ajout.

```html
<div class="tb tb-arc">
  <i aria-hidden="true"></i>
  <h2 aria-label="Oméa"><span>O</span><span>M</span><span>É</span><span>A</span></h2>
  <section><p>Tout ton travail au même endroit.</p><div><button type="button">Commencer</button><button type="button">En savoir plus</button></div></section>
</div>
```

```css
.tb-arc { --x: 50%; position: relative; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: clamp(20px, 8cqh, 44px); padding: 0 16px 18px; background: #020208; color: #fff; overflow: hidden; container-type: size; }
.tb-arc > i { position: absolute; inset: 0; -webkit-mask: radial-gradient(circle 70cqw at var(--x) 60%, #000 35%, #000c); mask: radial-gradient(circle 70cqw at var(--x) 60%, #000 35%, #000c); }
.tb-arc > i::before { content: ""; position: absolute; left: 50%; bottom: 40cqh; width: max(96cqw, 330px); aspect-ratio: 1; translate: -50%; border-radius: 50%; border: clamp(12px, 4.2cqw, 34px) solid #fff; filter: blur(3px); box-shadow: 0 0 22px 7px #6a5cff, 0 0 80px 24px #2a19ff, inset 0 0 22px 7px #6a5cff, inset 0 0 90px 24px #2414e0; animation: arc-souffle 4s ease-in-out infinite alternate; }
.tb-arc h2 { position: absolute; bottom: calc(40cqh + clamp(4px, 3cqw, 26px)); display: flex; justify-content: space-between; width: min(86%, 900px); font-size: clamp(44px, 15cqw, 124px); font-weight: 800; line-height: .8; } .tb-arc h2 span { transform: scaleX(1.25); text-shadow: 0 0 18px #020208, 0 2px 4px #0208; }
.tb-arc section { position: relative; display: grid; justify-items: center; gap: 12px; text-align: center; } .tb-arc section p { font-size: clamp(15px, 3cqw, 20px); font-weight: 600; } .tb-arc section div { display: flex; gap: 10px; } .tb-arc button { min-height: 44px; padding: 0 18px; border-radius: 99px; background: #fff; color: #06061a; font-weight: 700; } .tb-arc button + button { background: #2a1ed0; color: #fff; }
@keyframes arc-souffle { from { opacity: .82; } to { opacity: 1; scale: 1.015; } }
@media (prefers-reduced-motion: reduce) { .tb-arc > i::before { animation: none; } }
```

```js
function initArc(root = document) {
  root.querySelectorAll('.tb-arc').forEach(p => {
    p.addEventListener('pointermove', e => { const r = p.getBoundingClientRect(); p.style.setProperty('--x', Math.round((e.clientX - r.left) / r.width * 100) + '%'); });
    p.addEventListener('pointerleave', () => p.style.removeProperty('--x'));
  });
}
```

**Pièges** : le nom croise la partie la plus claire : garder son ombre sombre, et vérifier chaque lettre. Trois à cinq lettres ; au-delà, l'espacement disparaît sur téléphone.
