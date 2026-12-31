# 36. Bouton tactile

**Essayer** : enfonce la touche, garde-la appuyée, puis relâche.

**Tags** : bouton, 3D

**Quand** : l'action principale d'un écran calme, un lecteur, une télécommande, un clavier à l'écran. Une ou deux touches par page.

**Mouvement** : la touche a une face, une tranche et une épaisseur. À l'appui, la face descend jusqu'à la tranche en 0,06 s ; au relâchement, elle remonte en 0,2 s et dépasse à peine. Le contour extérieur ne bouge jamais.

**Origine** : « Tactile Button » de [dqnamo.com/lab](https://dqnamo.com/lab), vu en vidéo au repos seulement. Les durées et le code sont de la bibliothèque.

```html
<button class="fx-touche fx-focus" type="button"><span>Continuer <i aria-hidden="true">→</i></span></button>
```

```css
.fx-touche { --face: #3a3d42; --tranche: #141518; --epaisseur: 7px; padding: 0 0 var(--epaisseur); border: 0; border-radius: 16px; background: var(--tranche); box-shadow: 0 10px 18px -8px rgb(0 0 0 / .55); color: #fff; font: inherit; font-weight: 600; cursor: pointer; touch-action: manipulation; }
.fx-touche span { display: block; padding: 15px 28px; border-radius: inherit; background: linear-gradient(color-mix(in srgb, var(--face) 86%, #fff), var(--face)); box-shadow: inset 0 1px 0 rgb(255 255 255 / .28); transition: translate .2s var(--fx-spring-soft); }
.fx-touche i { font-style: normal; }
.fx-touche:is(:active, .is-down) span { translate: 0 calc(var(--epaisseur) - 1px); transition: translate .06s ease-out; }
.fx-touche:disabled { opacity: .55; cursor: default; }
@media (prefers-reduced-motion: reduce) { .fx-touche span { transition: none !important; } }
```

```js
// :active ne réagit pas à la touche Entrée : même enfoncement au clavier.
function initTouche(root = document) {
  root.querySelectorAll('.fx-touche').forEach(b => {
    b.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') b.classList.add('is-down'); });
    ['keyup', 'blur'].forEach(t => b.addEventListener(t, () => b.classList.remove('is-down')));
  });
}
```

**Pièges** : l'épaisseur fait partie du bouton, la compter dans l'alignement avec un champ voisin. Ne pas en mettre partout : à côté de boutons plats, elle dit « c'est ici ». L'action part au clic, pas à la fin du mouvement.
