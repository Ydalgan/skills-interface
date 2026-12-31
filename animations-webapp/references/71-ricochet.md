# 71. Ricochet

**Essayer** : suis le galet.

**Tags** : chargement, ludique

**Quand** : recherche dans beaucoup de résultats, exploration d'une carte ou d'un catalogue.

**À dire à Claude** : « skipping stone », la pastille qui bat devient un galet qui ricoche sur l'eau.

**Mouvement mesuré** : trois rebonds de plus en plus bas et courts ; à chaque contact, deux ronds s'élargissent sur l'eau. Le galet coule, puis tout recommence, en 2,6 s.

```html
<div class="ch" role="status" aria-label="Recherche en cours"><svg class="ch-galet" viewBox="0 0 260 130" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="3"><g style="--x:62px;--d:.55s"><ellipse rx="26" ry="7"/><ellipse rx="26" ry="7"/></g><g style="--x:142px;--d:1.1s"><ellipse rx="26" ry="7"/><ellipse rx="26" ry="7"/></g><g style="--x:204px;--d:1.55s"><ellipse rx="26" ry="7"/><ellipse rx="26" ry="7"/></g></g><ellipse class="ch-galet__pierre" rx="17" ry="8" fill="#ffa069"/></svg></div>
```

```css
.ch-galet { width: 280px; max-width: 100%; }
.ch-galet g g { translate: var(--x) 104px; } .ch-galet g ellipse { opacity: 0; animation: ch-onde 2.6s var(--d) infinite ease-out; } .ch-galet g ellipse + ellipse { animation-delay: calc(var(--d) + .14s); }
.ch-galet__pierre { animation: ch-galet 2.6s infinite; }
@keyframes ch-onde { 0% { scale: .15; opacity: 1; } 38% { scale: 1.15; opacity: 0; } 100% { opacity: 0; } }
@keyframes ch-galet { 0% { translate: 0 40px; rotate: -18deg; opacity: 0; animation-timing-function: cubic-bezier(.4, .3, .8, .7); } 5% { opacity: 1; } 21% { translate: 62px 97px; rotate: 8deg; animation-timing-function: cubic-bezier(.2, .6, .5, 1); } 32% { translate: 104px 48px; rotate: -12deg; animation-timing-function: cubic-bezier(.5, 0, .8, .4); } 42% { translate: 142px 97px; rotate: 8deg; animation-timing-function: cubic-bezier(.2, .6, .5, 1); } 51% { translate: 174px 70px; rotate: -8deg; animation-timing-function: cubic-bezier(.5, 0, .8, .4); } 60% { translate: 204px 98px; rotate: 10deg; opacity: 1; } 66%, 100% { translate: 214px 112px; rotate: 30deg; opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .ch-galet * { animation: none; } .ch-galet__pierre { translate: 130px 90px; } }
```

```css demo
.stage { background: #17348a; }
```

**Pièges** : pour une recherche qui répond en moins d'une demi-seconde, ne rien montrer : le galet n'aurait même pas touché l'eau.
