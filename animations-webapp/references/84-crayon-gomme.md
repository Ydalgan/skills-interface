# 84. Crayon qui gomme

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : bouton « Modifier », renommer, corriger une note.

**À dire à Claude** : « edit icon », le crayon se retourne, gomme et réécrit.

**Mouvement mesuré** : le crayon se retourne en 0,2 s, efface le trait de droite à gauche, se remet à l'endroit et réécrit en orange ; le trait redevient noir. 1,7 s.

```html
<button class="ic ic-crayon" type="button" aria-label="Modifier"><svg viewBox="0 0 48 48" aria-hidden="true"><path class="ic-crayon__trait" pathLength="1" d="M6 38q2.5-4 5 0t5 0 5 0 5 0"/><g class="ic-crayon__outil"><g><path class="plein" d="M26 38l2.5-8L39 14.5l6 4.5L34 34z"/><path d="M28.5 30l5.5 4M36.5 18l6 4.5"/></g></g></svg></button>
```

```css
.ic-crayon__trait { stroke-dasharray: 1 1.1; } .ic-crayon__outil g { transform-origin: 34.5px 27px; }
.ic-crayon[data-joue] .ic-crayon__outil { animation: ic-c1 1.7s ease-in-out; } .ic-crayon[data-joue] .ic-crayon__outil g { animation: ic-c2 1.7s ease-in-out; } .ic-crayon[data-joue] .ic-crayon__trait { animation: ic-c3 1.7s ease-in-out; }
@keyframes ic-c1 { 0%, 12% { translate: 0; } 40%, 54% { translate: -20px; } 86%, 100% { translate: 0; } }
@keyframes ic-c2 { 0% { rotate: 0deg; } 12%, 40% { rotate: 180deg; } 54%, 100% { rotate: 360deg; } }
@keyframes ic-c3 { 0%, 12% { stroke-dashoffset: 0; } 40%, 54% { stroke-dashoffset: 1; stroke: currentColor; } 55% { stroke: var(--accent); } 86% { stroke-dashoffset: 0; stroke: var(--accent); } 100% { stroke-dashoffset: 0; } }
```

**Pièges** : ouvrir le champ tout de suite, l'icône finit pendant ce temps. À moins de 24 px, le trait ondulé devient illisible : garder le crayon seul.
