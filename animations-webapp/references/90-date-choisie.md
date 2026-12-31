# 90. Date choisie

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : planifier, réserver, choisir une date.

**À dire à Claude** : « schedule icon », un point orange saute de jour en jour jusqu'au bon.

**Mouvement mesuré** : le point parcourt les jours en petits sauts, s'arrête et devient une coche ; les deux anneaux du haut sautent avec lui. 1,9 s, puis retour au dessin de départ.

```html
<button class="ic ic-date" type="button" aria-label="Choisir une date"><svg viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="9" width="36" height="34" rx="6"/><path d="M6 19h36"/><path class="anneaux" d="M16 5v8M32 5v8"/><path class="jours" d="M15 27h.01M24 27h.01M33 27h.01M15 35h.01M33 35h.01"/><path class="jours ici" d="M24 35h.01"/><path class="saute" d="M15 27h.01"/><path class="coche" pathLength="1" d="M19.5 35l3.5 3.5 6-7"/></svg></button>
```

```css
.ic-date .jours { stroke-width: 4; } .ic-date .saute { stroke: var(--accent); stroke-width: 5; opacity: 0; } .ic-date .coche { stroke: var(--accent); stroke-dasharray: 1 1.2; stroke-dashoffset: 1.1; }
.ic-date[data-joue] .saute { animation: ic-d1 1.9s ease-in-out; } .ic-date[data-joue] .ici { animation: ic-d2 1.9s; } .ic-date[data-joue] .coche { animation: ic-d3 1.9s; } .ic-date[data-joue] .anneaux { animation: ic-d4 1.9s; }
@keyframes ic-d1 { 0% { opacity: 1; translate: 0; } 6% { translate: 4.5px -4px; } 12% { translate: 9px 0; } 18% { translate: 13.5px -4px; } 24% { translate: 18px 0; } 38% { translate: 9px 8px; opacity: 1; } 42%, 100% { translate: 9px 8px; opacity: 0; } }
@keyframes ic-d2 { 0%, 34% { opacity: 1; } 38%, 84% { opacity: 0; } 90%, 100% { opacity: 1; } }
@keyframes ic-d3 { 0%, 38% { stroke-dashoffset: 1.1; } 54%, 76% { stroke-dashoffset: 0; } 88%, 100% { stroke-dashoffset: 1.1; } }
@keyframes ic-d4 { 0%, 42% { translate: 0; stroke: currentColor; } 48% { translate: 0 -3px; stroke: var(--accent); } 56% { translate: 0; } 78% { stroke: var(--accent); } 92% { stroke: currentColor; } }
```

**Pièges** : à jouer quand la date est validée. Sur le bouton qui ouvre le calendrier, l'animation raconterait une chose pas encore faite.
