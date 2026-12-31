# 70. Assiettes qui tournent

**Essayer** : regarde les assiettes vaciller.

**Tags** : chargement, ludique

**Quand** : synchronisation de plusieurs appareils, comptes ou fichiers : une assiette chacun.

**À dire à Claude** : « spinning plates », les trois barres deviennent des assiettes sur des bâtons.

**Mouvement mesuré** : chaque assiette tourne et vacille à son rythme, penchée jusqu'à 20°, sans jamais tomber.

```html
<div class="ch" role="status" aria-label="Synchronisation de 3 appareils"><svg class="ch-assiettes" viewBox="0 0 220 180" aria-hidden="true"><g style="--v:1.15s"><path d="M40 98v90"/><g><ellipse cx="40" cy="96" rx="33" ry="10"/><ellipse class="r" cx="40" cy="95" rx="20" ry="5" pathLength="100"/></g></g><g style="--v:.9s"><path d="M110 58v130"/><g><ellipse cx="110" cy="56" rx="33" ry="10"/><ellipse class="r" cx="110" cy="55" rx="20" ry="5" pathLength="100"/></g></g><g style="--v:1.35s"><path d="M180 82v110"/><g><ellipse cx="180" cy="80" rx="33" ry="10"/><ellipse class="r" cx="180" cy="79" rx="20" ry="5" pathLength="100"/></g></g></svg></div>
```

```css
.ch-assiettes { width: 240px; } .ch-assiettes path { stroke: #c9303c; stroke-width: 8; stroke-linecap: round; }
.ch-assiettes ellipse { fill: #fff; stroke: #0002; stroke-width: 1; } .ch-assiettes .r { fill: none; stroke: #c9303c; stroke-width: 3; stroke-dasharray: 34 16; animation: ch-rond calc(var(--v) * .7) linear infinite; }
.ch-assiettes g g { transform-box: fill-box; transform-origin: center; animation: ch-vacille var(--v) ease-in-out infinite; }
@keyframes ch-rond { to { stroke-dashoffset: -100; } }
@keyframes ch-vacille { 0%, 100% { rotate: -5deg; } 22% { rotate: 16deg; translate: 2px 1px; } 50% { rotate: 3deg; } 74% { rotate: -20deg; translate: -2px 2px; } }
@media (prefers-reduced-motion: reduce) { .ch-assiettes * { animation: none !important; } }
```

```css demo
.stage { background: #f78fa2; }
```

**Pièges** : si un appareil échoue, le nommer en toutes lettres ; ne pas laisser l'animation tourner sans fin.
