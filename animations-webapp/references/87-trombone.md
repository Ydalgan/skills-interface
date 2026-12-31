# 87. Trombone qui s'accroche

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : ajouter une pièce jointe à un message, un devis, une fiche.

**À dire à Claude** : « attach icon », le trombone glisse sur la note.

**Mouvement mesuré** : le trombone se soulève, devient orange et se raccroche avec un petit rebond ; les deux lignes de texte se réécrivent en même temps. 1,6 s.

```html
<button class="ic ic-trombone" type="button" aria-label="Joindre un fichier"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M12 14H9a3 3 0 0 0-3 3v24a3 3 0 0 0 3 3h22l10-10V17a3 3 0 0 0-3-3H24M31 44v-7a3 3 0 0 1 3-3h7"/><path class="lignes" pathLength="1" d="M13 28h18"/><path class="lignes" pathLength="1" d="M13 35h9"/><path class="agrafe" d="M18 12v9a3 3 0 0 0 6 0V9a5.5 5.5 0 0 0-11 0v12"/></svg></button>
```

```css
.ic-trombone .lignes { stroke-dasharray: 1 1.1; }
.ic-trombone[data-joue] .agrafe { animation: ic-t1 1.6s; } .ic-trombone[data-joue] .lignes { animation: ic-t2 1.6s; }
@keyframes ic-t1 { 0% { translate: 0; animation-timing-function: ease-out; } 14% { translate: 0 -5px; rotate: 2deg; stroke: currentColor; } 28% { translate: 0 -5px; stroke: var(--accent); animation-timing-function: ease-in; } 40% { translate: 0 1.5px; } 48%, 100% { translate: 0; } 78% { stroke: var(--accent); } 94% { stroke: currentColor; } }
@keyframes ic-t2 { 0%, 12% { stroke-dashoffset: 0; } 22% { stroke-dashoffset: 1; stroke: currentColor; } 24% { stroke-dashoffset: 1; stroke: var(--accent); } 44%, 78% { stroke-dashoffset: 0; stroke: var(--accent); } 94% { stroke: currentColor; } }
```

**Pièges** : jouer l'animation quand le fichier est vraiment joint, pas à l'ouverture du choix de fichier.
