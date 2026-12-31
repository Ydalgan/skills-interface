# 91. Globe et repère

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : langue, pays, zone de livraison, lieu d'un chantier.

**À dire à Claude** : « region icon », le globe tourne et un repère se plante.

**Mouvement mesuré** : les méridiens tournent pendant 0,7 s en ralentissant, le repère orange jaillit et rebondit une fois, puis se range. 2 s.

```html
<button class="ic ic-globe" type="button" aria-label="Choisir un pays"><svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="19"/><path d="M5 24h38"/><ellipse class="m1" cx="24" cy="24" rx="9" ry="19"/><ellipse class="m2" cx="24" cy="24" rx="19" ry="19"/><g class="repere"><path class="plein" d="M24 28c-5-5.5-8-8.5-8-13a8 8 0 0 1 16 0c0 4.5-3 7.5-8 13z"/><path d="M24 15h.01" stroke-width="5"/></g></svg></button>
```

```css
.ic-globe .repere { stroke: var(--accent); transform-origin: 24px 28px; scale: 0; }
.ic-globe[data-joue] .m1 { animation: ic-g1 .8s cubic-bezier(.3, .2, .4, 1); } .ic-globe[data-joue] .m2 { animation: ic-g2 .8s cubic-bezier(.3, .2, .4, 1); } .ic-globe[data-joue] .repere { animation: ic-g3 2s; }
@keyframes ic-g1 { 25%, 75% { rx: 0; } 0%, 50%, 100% { rx: 9px; } }
@keyframes ic-g2 { 0%, 50%, 100% { rx: 19px; } 25%, 75% { rx: 13px; } }
@keyframes ic-g3 { 0%, 30% { scale: 0; animation-timing-function: cubic-bezier(.2, .8, .4, 1); } 42% { scale: 1.18; } 50%, 82% { scale: 1; } 94%, 100% { scale: 0; } }
```

**Pièges** : pour la langue, écrire aussi son nom (« Français ») : un globe seul se confond avec « site web ».
