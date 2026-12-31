# 64. Corde à sauter

**Essayer** : regarde la balle sauter.

**Tags** : chargement, ludique

**Quand** : quelqu'un écrit, un assistant réfléchit : l'attente de quelques secondes d'une réponse.

**À dire à Claude** : « jump rope », les trois points « en train d'écrire » deviennent une balle qui saute à la corde.

**Mouvement mesuré** : deux points tiennent la corde, elle fait un tour par seconde. La balle jaune saute quand la corde passe dessous et s'écrase un peu en retombant.

```html
<div class="ch" role="status" aria-label="Réponse en cours d'écriture"><svg class="ch-corde" viewBox="0 0 200 120" aria-hidden="true"><path class="ch-corde__fil" d="M44 62Q100 122 156 62" fill="none" stroke="#fff" stroke-width="5"/><ellipse class="ch-corde__balle" cx="100" cy="88" rx="14" ry="14" fill="#ffd23f"/><circle cx="44" cy="62" r="12" fill="#fff"/><circle cx="156" cy="62" r="12" fill="#fff"/></svg></div>
```

```css
.ch-corde { width: 240px; }
.ch-corde__fil { animation: ch-corde 1s linear infinite; }
.ch-corde__balle { transform-origin: 100px 102px; animation: ch-saute 1s infinite; }
@keyframes ch-corde { 0%, 100% { d: path("M44 62Q100 146 156 62"); } 25% { d: path("M44 62Q100 62 156 62"); } 50% { d: path("M44 62Q100 -22 156 62"); } 75% { d: path("M44 62Q100 62 156 62"); } }
@keyframes ch-saute { 0%, 100% { translate: 0 -34px; animation-timing-function: ease-in; } 32% { translate: 0; scale: 1; } 42% { translate: 0; scale: 1.2 .75; } 66% { translate: 0; scale: .92 1.08; animation-timing-function: ease-out; } }
@media (prefers-reduced-motion: reduce) { .ch-corde * { animation: none; } }
```

```css demo
.stage { background: #1f6fe8; }
```

**Pièges** : `d: path()` ne s'anime pas dans les anciens Safari : la corde y reste immobile, la balle saute quand même. Retirer l'indicateur dès que la réponse s'affiche.
