# 89. Micro coupé

**Essayer** : touche l'icône, puis encore.

**Tags** : icône, bouton, interrupteur

**Quand** : appel, dictée, enregistrement, son d'une vidéo.

**À dire à Claude** : « mute icon », la barre se trace puis s'efface.

**Mouvement mesuré** : la barre orange se trace en 0,25 s, avec un vide de chaque côté. Quand le son revient, elle s'efface et deux ondes partent du micro.

```html
<button class="ic ic-micro" type="button" aria-label="Couper le micro" aria-pressed="false"><svg viewBox="0 0 48 48" aria-hidden="true"><g class="corps"><rect x="18" y="5" width="12" height="22" rx="6"/><path d="M11 22a13 13 0 0 0 26 0M24 35v7M17 42h14"/></g><path class="barre vide" pathLength="1" d="M7 6l34 34"/><path class="barre" pathLength="1" d="M7 6l34 34"/><g class="ondes"><path d="M10 10q-3 6 0 12M38 10q3 6 0 12"/><path d="M5 7q-4 9 0 18M43 7q4 9 0 18"/></g></svg></button>
```

```css
.ic-micro .barre { stroke: var(--accent); stroke-dasharray: 1 1.2; stroke-dashoffset: 1.1; transition: stroke-dashoffset .25s ease-out; } .ic-micro .vide { stroke: var(--fond); stroke-width: 9; stroke-linecap: butt; } .ic-micro[aria-pressed=true] .barre { stroke-dashoffset: 0; }
.ic-micro .ondes { stroke: var(--accent); } .ic-micro .ondes path { opacity: 0; } .ic-micro .corps { transform-origin: 24px 42px; }
.ic-micro[data-joue] .corps { animation: ic-p1 .4s; } .ic-micro[data-joue][aria-pressed=false] .ondes path { animation: ic-p2 .6s .15s; } .ic-micro[data-joue][aria-pressed=false] .ondes path + path { animation-delay: .28s; }
@keyframes ic-p1 { 40% { scale: 1.06 .93; } 70% { scale: .98 1.03; } }
@keyframes ic-p2 { 30%, 60% { opacity: 1; } }
```

**Pièges** : la barre ne suffit pas : garder `aria-pressed`, et écrire « Micro coupé » à l'écran pendant un appel.
