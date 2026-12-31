# 10. Cœur liquide

**Essayer** : clique sur le cœur, puis reclique.

**Tags** : bouton, ludique

**Quand** : favori, « j'aime », objectif atteint. La même technique remplit toute forme SVG (goutte, jauge, badge).

**Mouvement mesuré** : le cœur vide se remplit par le bas en 0,55 s environ. Deux vagues décalées ondulent à la surface, celle du fond plus claire. Une fois plein, tout est calme.

```html
<button class="fx-heart fx-focus" type="button" aria-pressed="false" aria-label="Ajouter aux favoris">
  <svg viewBox="0 0 100 90" aria-hidden="true">
    <clipPath id="fx-heart-clip"><path d="M50 88C18 64 2 47 2 27A24 24 0 0 1 50 17 24 24 0 0 1 98 27C98 47 82 64 50 88Z"/></clipPath>
    <g class="fx-heart__clip" clip-path="url(#fx-heart-clip)">
      <rect class="fx-heart__glass" width="100" height="90"/>
      <g class="fx-heart__level">
        <path class="fx-heart__wave is-back" d="M-100 0q25-12 50 0t50 0 50 0 50 0 50 0 50 0V130H-100Z"/>
        <path class="fx-heart__wave" d="M-100 4q25 12 50 0t50 0 50 0 50 0 50 0 50 0V130H-100Z"/>
      </g>
    </g>
    <path class="fx-heart__line" d="M50 88C18 64 2 47 2 27A24 24 0 0 1 50 17 24 24 0 0 1 98 27C98 47 82 64 50 88Z"/>
  </svg>
</button>
```

```css
.fx-heart { width: 96px; padding: 6px; border: 0; border-radius: 20px; background: none; color: inherit; cursor: pointer; }
.fx-heart svg { display: block; width: 100%; overflow: visible; }
.fx-heart__glass { fill: rgb(127 127 127 / .22); }
.fx-heart__line { fill: none; stroke: currentColor; stroke-width: 2; }
.fx-heart__level { transform: translateY(102px); transition: transform .4s ease-in; }
.fx-heart[aria-pressed="true"] .fx-heart__level { transform: translateY(-16px); transition: transform .65s cubic-bezier(.45, 0, .3, 1); }
.fx-heart__wave { fill: var(--fx-like); animation: fx-slosh .7s linear infinite paused; }
.fx-heart__wave.is-back { opacity: .5; animation-duration: 1s; animation-direction: reverse; }
.fx-heart.is-moving .fx-heart__wave { animation-play-state: running; }
@keyframes fx-slosh { to { transform: translateX(-100px); } }
@media (prefers-reduced-motion: reduce) { .fx-heart .fx-heart__level { transition: none; } .fx-heart .fx-heart__wave { animation: none; } }
```

```js
let fxHeartId = 0;
function initHeart(root = document) {
  root.querySelectorAll('.fx-heart').forEach(btn => {
    const id = `fx-heart-clip-${++fxHeartId}`; // identifiant unique par cœur dans la page
    btn.querySelector('clipPath').id = id;
    btn.querySelector('.fx-heart__clip').setAttribute('clip-path', `url(#${id})`);
    const level = btn.querySelector('.fx-heart__level');
    btn.addEventListener('click', () => {
      const on = btn.getAttribute('aria-pressed') !== 'true';
      if (!fxReduced()) btn.classList.add('is-moving'); // les vagues ne tournent que pendant le mouvement
      btn.setAttribute('aria-pressed', on);
      btn.dispatchEvent(new CustomEvent('fx:change', { bubbles: true, detail: { on } }));
    });
    level.addEventListener('transitionend', () => btn.classList.remove('is-moving'));
  });
}
```

**Pièges** : la vague a une période de 100 unités et avance d'exactement 100, sinon la boucle saute. Garder le même `aria-label` dans les deux états, c'est `aria-pressed` qui change. Pour une autre forme, remplacer le tracé aux deux endroits (contour et `<clipPath>`). Ne pas remplacer ce `<clipPath>` par `clip-path: path()` en CSS : le repère serait celui des vagues, plus larges que le cœur, et le masque se décalerait.
