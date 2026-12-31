# 88. Flèches qui s'échangent

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : lecture aléatoire, mélanger une liste, inverser deux valeurs.

**À dire à Claude** : « shuffle icon », les deux flèches se croisent et échangent leur place.

**Mouvement mesuré** : les flèches filent vers la droite, disparaissent et rentrent par la gauche, l'une d'elles en orange. 1,3 s.

```html
<button class="ic ic-melange" type="button" aria-label="Mélanger"><svg viewBox="0 0 48 48" aria-hidden="true"><path class="a" pathLength="1" d="M5 14h7c11 0 13 20 24 20h6"/><path class="b dessous" pathLength="1" d="M5 34h7c11 0 13-20 24-20h6"/><path class="b" pathLength="1" d="M5 34h7c11 0 13-20 24-20h6"/><path class="pointes" d="M37 8.5l5.5 5.5-5.5 5.5"/><path class="pointes" d="M37 28.5l5.5 5.5-5.5 5.5"/></svg></button>
```

```css
.ic-melange path:not(.pointes) { stroke-dasharray: 1 1.1; } .ic-melange .dessous { stroke: var(--fond); stroke-width: 8; stroke-dasharray: .22 2 !important; stroke-dashoffset: -.39; }
.ic-melange[data-joue] :is(.a, .b:not(.dessous)) { animation: ic-m1 1.3s ease-in-out; } .ic-melange[data-joue] .b:not(.dessous) { animation-name: ic-m1, ic-m3; animation-delay: .06s; } .ic-melange[data-joue] .pointes { animation: ic-m2 1.3s ease-in-out; } .ic-melange[data-joue] .pointes:nth-of-type(4) { animation-name: ic-m2, ic-m3; }
@keyframes ic-m1 { 0% { stroke-dashoffset: 0; } 28% { stroke-dashoffset: -1.05; } 28.1% { stroke-dashoffset: 1.05; } 62%, 100% { stroke-dashoffset: 0; } }
@keyframes ic-m2 { 0% { translate: 0; opacity: 1; } 16% { translate: 4px; opacity: 0; } 48% { translate: -7px; opacity: 0; } 62%, 100% { translate: 0; opacity: 1; } }
@keyframes ic-m3 { 0%, 24% { stroke: currentColor; } 30%, 80% { stroke: var(--accent); } 100% { stroke: currentColor; } }
```

**Pièges** : si le mélange reste actif, garder la couleur et poser `aria-pressed`. S'il s'agit d'une action unique, revenir au noir comme ici.
