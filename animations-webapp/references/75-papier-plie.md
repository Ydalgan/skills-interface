# 75. Papier plié

**Essayer** : regarde les coins se plier.

**Tags** : chargement

**Quand** : préparation d'un document, d'un courrier, d'un devis.

**À dire à Claude** : « paper fold », un carré dont les quatre coins se rabattent.

**Mouvement mesuré** : les coins se plient un par un vers le centre en 0,35 s, côté orange dessus, jusqu'à former un losange. Puis ils se déplient dans l'autre sens.

```html
<div class="ch" role="status" aria-label="Préparation du document"><div class="ch-pli" aria-hidden="true"><i></i><i></i><i></i><i></i></div><p>Préparation du document</p></div>
```

```css
.ch-pli { position: relative; width: 130px; height: 130px; margin: 14px auto; perspective: 500px; filter: drop-shadow(0 6px 8px #0002); } .ch-pli::before { content: ""; position: absolute; inset: 0; background: #fff; clip-path: polygon(50% 0, 100% 50%, 50% 100%, 0 50%); }
.ch-pli i { position: absolute; top: 0; left: 0; width: 50%; height: 50%; transform-style: preserve-3d; transform-origin: 100% 100%; } .ch-pli i:nth-child(2) { rotate: 90deg; } .ch-pli i:nth-child(3) { rotate: 180deg; } .ch-pli i:nth-child(4) { rotate: 270deg; }
.ch-pli i::before, .ch-pli i::after { content: ""; position: absolute; inset: 0; background: #fff; clip-path: polygon(0 0, 101% 0, 0 101%); backface-visibility: hidden; transform-origin: 50% 50%; animation: ch-pli 4s ease-in-out infinite; }
.ch-pli i::after { background: #ff7a14; clip-path: polygon(100% 100%, 100% -1%, -1% 100%); --plus: 180deg; }
.ch-pli i:nth-child(2)::before, .ch-pli i:nth-child(2)::after { animation-name: ch-pli2; } .ch-pli i:nth-child(3)::before, .ch-pli i:nth-child(3)::after { animation-name: ch-pli3; } .ch-pli i:nth-child(4)::before, .ch-pli i:nth-child(4)::after { animation-name: ch-pli4; }
@keyframes ch-pli { 0%, 4%, 96%, 100% { transform: rotate3d(1, -1, 0, var(--plus, 0deg)); } 13%, 87% { transform: rotate3d(1, -1, 0, calc(var(--plus, 0deg) + 180deg)); } }
@keyframes ch-pli2 { 0%, 13%, 87%, 100% { transform: rotate3d(1, -1, 0, var(--plus, 0deg)); } 22%, 78% { transform: rotate3d(1, -1, 0, calc(var(--plus, 0deg) + 180deg)); } }
@keyframes ch-pli3 { 0%, 22%, 78%, 100% { transform: rotate3d(1, -1, 0, var(--plus, 0deg)); } 31%, 69% { transform: rotate3d(1, -1, 0, calc(var(--plus, 0deg) + 180deg)); } }
@keyframes ch-pli4 { 0%, 31%, 69%, 100% { transform: rotate3d(1, -1, 0, var(--plus, 0deg)); } 40%, 60% { transform: rotate3d(1, -1, 0, calc(var(--plus, 0deg) + 180deg)); } }
@media (prefers-reduced-motion: reduce) { .ch-pli i::before, .ch-pli i::after { animation: none; } .ch-pli i::before { opacity: 1; } .ch-pli i::after { transform: rotate3d(1, -1, 0, 180deg); } }
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : garder des couleurs franchement différentes entre l'endroit et l'envers, sinon le pli ne se voit pas.
