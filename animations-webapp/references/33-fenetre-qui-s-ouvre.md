# 33. Fenêtre qui s'ouvre

**Essayer** : fais défiler à l'intérieur du cadre.

**Tags** : défilement, image, haut de page

**Quand** : première image forte d'une page d'accueil ou d'un cas client : l'image commence en fente et finit en plein écran, avec le titre par-dessus.

**Mouvement mesuré** : un trait vertical s'élargit en fenêtre, les mots s'écartent autour de lui, puis l'image remplit l'écran et le titre se recompose dessus en blanc.

```html
<div class="fx-view" tabindex="0" role="region" aria-label="Fenêtre qui s'ouvre"><div class="fx-window"><div class="fx-window__vue">
  <span aria-hidden="true">On crée</span><span aria-hidden="true">des lieux</span>
  <div class="fx-window__image"></div><h3>On crée des lieux</h3>
</div></div></div>
```

```css
.fx-window { height: 900px; }
.fx-window__vue { --p: 0; --o: clamp(0, var(--p) * 1.25, 1); position: sticky; top: 0; height: 250px; overflow: hidden; background: #fff; color: #16181d; font-family: Georgia, serif; }
.fx-window__image { position: absolute; inset: 0; background: radial-gradient(circle at 25% 20%, #6d5bd0, #0000 45%), radial-gradient(circle at 80% 75%, #3f6bff, #0000 40%), #0b0b16; clip-path: inset(calc(12% * (1 - var(--o))) calc(49.4% * (1 - var(--o))) round calc(10px * (1 - var(--o)))); }
.fx-window span { position: absolute; font-size: 24px; }
.fx-window span:nth-child(1) { left: 16%; top: 26%; translate: calc(var(--o) * -160px) 0; }
.fx-window span:nth-child(2) { right: 14%; top: 60%; translate: calc(var(--o) * 160px) 0; }
.fx-window h3 { position: absolute; inset: auto 0 34px; margin: 0; text-align: center; font-size: 30px; font-weight: 400; color: #fff; opacity: clamp(0, (var(--p) - .8) * 8, 1); translate: 0 calc(12px * (1 - clamp(0, (var(--p) - .8) * 8, 1))); }
@media (prefers-reduced-motion: reduce) { .fx-window { height: auto; } .fx-window__vue { --p: 1 !important; } }
```

```js
function initWindow(root = document) {
  root.querySelectorAll('.fx-window').forEach(el => {
    const vue = el.querySelector('.fx-window__vue');
    if (!fxReduced()) fxScroll(el, p => vue.style.setProperty('--p', p));
  });
}
```

**Pièges** : c'est le défilement qui pilote, jamais une durée : l'utilisateur peut revenir en arrière. Le vrai titre reste dans la page dès le départ pour les moteurs de recherche. Sur une vraie page, remplacer 250 px par `100vh` et prévoir une piste de deux à trois écrans.
