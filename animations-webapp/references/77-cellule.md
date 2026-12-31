# 77. Cellule qui se divise

**Essayer** : regarde la goutte se partager.

**Tags** : chargement

**Quand** : duplication, tri, séparation d'un fichier, traitement en deux parties.

**À dire à Claude** : « cell split », une goutte se divise puis se rejoint.

**Mouvement mesuré** : la goutte s'étire, se pince et donne deux gouttes qui tournent d'un tiers de tour, puis se retrouvent. 2,4 s par cycle.

```html
<div class="ch" role="status" aria-label="Traitement en cours"><svg class="ch-cellule" viewBox="0 0 200 180" aria-hidden="true"><defs><filter id="ch-colle" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="8"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 24 -10"/></filter></defs><g filter="url(#ch-colle)" fill="#ff7a14"><g class="ch-cellule__tour"><circle cx="100" cy="90" r="34"/><circle class="b" cx="100" cy="90" r="34"/></g></g></svg><p>Traitement en cours</p></div>
```

```css
.ch-cellule { width: 210px; } .ch-cellule__tour { transform-origin: 100px 90px; animation: ch-tourne 2.4s cubic-bezier(.5, 0, .5, 1) infinite; }
.ch-cellule circle { transform-origin: 100px 90px; animation: ch-part 2.4s cubic-bezier(.5, 0, .5, 1) infinite; --v: -46px; } .ch-cellule .b { --v: 46px; }
@keyframes ch-tourne { 0%, 12% { rotate: -40deg; } 88%, 100% { rotate: 140deg; } }
@keyframes ch-part { 0%, 12%, 88%, 100% { translate: 0; scale: 1.2; } 42%, 58% { translate: 0 var(--v); scale: .92; } }
@media (prefers-reduced-motion: reduce) { .ch-cellule * { animation: none; } }
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : le filtre qui colle les gouttes demande du calcul : pas plus d'un ou deux à l'écran, et pas en très grand.
