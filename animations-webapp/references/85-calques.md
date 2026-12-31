# 85. Calque ajouté

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : ajouter un calque sur un plan, une version, un élément dans une pile.

**À dire à Claude** : « layers icon », une feuille orange se pose sur la pile.

**Mouvement mesuré** : la feuille tombe d'en haut en 0,25 s, la pile s'enfonce d'un cran et celle du dessous s'efface. L'orange descend ensuite d'étage en étage avant de disparaître.

```html
<button class="ic ic-calques" type="button" aria-label="Ajouter un calque"><svg viewBox="0 0 48 48" aria-hidden="true"><path class="plein d" d="M24 24L42 32L24 40L6 32z"/><path class="plein c" d="M24 16L42 24L24 32L6 24z"/><path class="plein b" d="M24 8L42 16L24 24L6 16z"/><path class="plein a" d="M24 8L42 16L24 24L6 16z"/></svg></button>
```

```css
.ic-calques .a { opacity: 0; }
.ic-calques[data-joue] .a { animation: ic-l1 1.5s; } .ic-calques[data-joue] .b { animation: ic-l2 1.5s; } .ic-calques[data-joue] .c { animation: ic-l3 1.5s; } .ic-calques[data-joue] .d { animation: ic-l4 1.5s; }
@keyframes ic-l1 { 0% { translate: 0 -14px; opacity: 0; animation-timing-function: ease-in; } 16% { translate: 0; opacity: 1; animation-timing-function: ease-out; } 22% { translate: 0 2px; } 30%, 100% { translate: 0; opacity: 1; } 0%, 62% { stroke: var(--accent); } 74% { stroke: currentColor; } }
@keyframes ic-l2 { 0%, 14% { translate: 0; } 26%, 100% { translate: 0 8px; } 66% { stroke: currentColor; } 74% { stroke: var(--accent); } 86% { stroke: currentColor; } }
@keyframes ic-l3 { 0%, 14% { translate: 0; } 26%, 100% { translate: 0 8px; } 76% { stroke: currentColor; } 86% { stroke: var(--accent); } 98% { stroke: currentColor; } }
@keyframes ic-l4 { 0%, 14% { translate: 0; opacity: 1; } 28%, 100% { translate: 0 8px; opacity: 0; } }
```

**Pièges** : chaque feuille est remplie avec la couleur du fond (`--fond`) pour cacher celle du dessous : la régler sur la couleur du bouton.
