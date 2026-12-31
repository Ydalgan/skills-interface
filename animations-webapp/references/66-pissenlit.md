# 66. Pissenlit

**Essayer** : regarde les graines s'envoler.

**Tags** : chargement, ludique

**Quand** : relève de messages, recherche de nouveautés, actualisation.

**À dire à Claude** : « dandelion », les rayons du spinner deviennent des graines soufflées une à une.

**Mouvement mesuré** : douze graines partent dans l'ordre des aiguilles d'une montre, à 0,2 s d'écart, poussées vers la droite. Puis la fleur repousse.

```html
<div class="ch" role="status" aria-label="Recherche de nouveaux messages"><svg class="ch-pissenlit" viewBox="-90 -70 200 180" aria-hidden="true"><path d="M0 6Q-3 60 4 108" fill="none" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/><g fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round"><g transform="rotate(0)"><g class="ch-pissenlit__g" style="--a:0deg;--d:0.0s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(30)"><g class="ch-pissenlit__g" style="--a:30deg;--d:0.22s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(60)"><g class="ch-pissenlit__g" style="--a:60deg;--d:0.43s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(90)"><g class="ch-pissenlit__g" style="--a:90deg;--d:0.65s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(120)"><g class="ch-pissenlit__g" style="--a:120deg;--d:0.87s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(150)"><g class="ch-pissenlit__g" style="--a:150deg;--d:1.08s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(180)"><g class="ch-pissenlit__g" style="--a:180deg;--d:1.3s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(210)"><g class="ch-pissenlit__g" style="--a:210deg;--d:1.52s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(240)"><g class="ch-pissenlit__g" style="--a:240deg;--d:1.73s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(270)"><g class="ch-pissenlit__g" style="--a:270deg;--d:1.95s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(300)"><g class="ch-pissenlit__g" style="--a:300deg;--d:2.17s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g><g transform="rotate(330)"><g class="ch-pissenlit__g" style="--a:330deg;--d:2.38s"><path d="M0-14V-40M0-32l-8-9M0-32l8-9M0-39l-5-9M0-39l5-9"/></g></g></g><circle r="10" fill="#ffd23f"/></svg></div>
```

```css
.ch-pissenlit { width: 230px; overflow: visible; }
.ch-pissenlit__g { animation: ch-graine 4.2s var(--d) infinite backwards; }
@keyframes ch-graine { 0% { transform: scale(0); } 7%, 26% { transform: none; opacity: 1; } 46% { transform: rotate(calc(-1 * var(--a))) translate(80px, -36px) rotate(var(--a)) rotate(50deg); opacity: 0; } 47%, 100% { transform: scale(0); opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .ch-pissenlit__g { animation: none; } }
```

```css demo
.stage { background: #088060; }
```

**Pièges** : prévoir de la place à droite pour les graines. Ce chargement ne dit pas combien il reste : pour un envoi mesurable, prendre ANIM-67.
