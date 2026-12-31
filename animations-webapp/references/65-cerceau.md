# 65. Cerceau

**Essayer** : regarde le bonhomme danser.

**Tags** : chargement, ludique

**Quand** : enregistrement automatique, petite attente sans pourcentage connu.

**À dire à Claude** : « hula hoop », l'anneau qui tourne devient un cerceau autour d'un bonhomme.

**Mouvement mesuré** : le corps ondule de gauche à droite, le cerceau penche de l'autre côté et tourne autour de la taille, un tour par seconde.

```html
<div class="ch" role="status" aria-label="Enregistrement des modifications"><svg class="ch-cerceau" viewBox="0 0 200 180" aria-hidden="true"><g class="ch-cerceau__tour derriere"><ellipse cx="100" cy="112" rx="66" ry="20"/></g><path class="ch-cerceau__corps" d="M100 74Q92 112 100 172" fill="none" stroke="#fff3de" stroke-width="32" stroke-linecap="round"/><circle class="ch-cerceau__tete" cx="100" cy="34" r="19" fill="#1d2452"/><g class="ch-cerceau__tour"><path d="M34 112a66 20 0 0 0 132 0"/><path class="ch-cerceau__reflet" d="M34 112a66 20 0 0 0 132 0" pathLength="100"/></g></svg></div>
```

```css
.ch-cerceau { width: 210px; }
.ch-cerceau__tour { fill: none; stroke: #1d2452; stroke-width: 9; transform-origin: 100px 112px; animation: ch-penche 1s ease-in-out infinite; }
.ch-cerceau__reflet { stroke: #fff3de; stroke-width: 5; stroke-dasharray: 22 200; stroke-linecap: round; animation: ch-reflet 1s linear infinite; }
.ch-cerceau__corps { animation: ch-corps 1s ease-in-out infinite; } .ch-cerceau__tete { animation: ch-tete 1s ease-in-out infinite; }
@keyframes ch-penche { 0%, 100% { rotate: -9deg; translate: -5px 2px; } 50% { rotate: 9deg; translate: 5px -2px; } }
@keyframes ch-reflet { from { stroke-dashoffset: 22; } to { stroke-dashoffset: -100; } }
@keyframes ch-corps { 0%, 100% { d: path("M98 74Q114 112 100 172"); } 50% { d: path("M102 74Q86 112 100 172"); } }
@keyframes ch-tete { 0%, 100% { translate: -4px; } 50% { translate: 4px; } }
@media (prefers-reduced-motion: reduce) { .ch-cerceau * { animation: none; } }
```

```css demo
.stage { background: #ff6b3d; }
```

**Pièges** : afficher « Enregistré » à la fin, sinon on ne sait pas si c'est fait. Sous 300 ms, ne rien montrer.
