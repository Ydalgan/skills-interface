# 62. Ballon

**Essayer** : gonfle le ballon, puis fais-le éclater.

**Tags** : interrupteur, ludique

**Quand** : anniversaire, lancement, mode vacances, « me laisser tranquille ».

**À dire à Claude** : « let go toggle », le bouton est un ballon qui se dégonfle, s'envole et regonfle.

**Mouvement mesuré** : lâché, le ballon file en boucle hors de la piste en rapetissant, revient à droite et se regonfle en jaune, le tout en 1,5 s. Au retour il éclate d'un coup et un nouveau gonfle à gauche.

```html
<button class="it it-ballon" type="button" role="switch" aria-checked="false" aria-label="Mode vacances"><svg viewBox="0 0 160 74" aria-hidden="true"><rect class="it__piste" width="160" height="74" rx="37"/><g class="it-ballon__un"><path d="M37 66l-5 7h10z" fill="#e8e4dc"/><circle cx="37" cy="37" r="30" fill="#fff"/><path d="M20 30a19 19 0 0 1 11-11" stroke="#dcd8cf" stroke-width="4" stroke-linecap="round" fill="none"/></g><g class="it-ballon__deux"><path d="M123 66l-5 7h10z" fill="#e0a800"/><circle cx="123" cy="37" r="30" fill="#ffd338"/><path d="M106 30a19 19 0 0 1 11-11" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none"/></g><path class="it-ballon__clac" d="M123 -1L129 12L139 3L139 17L153 13L146 26L160 29L149 37L160 45L146 48L153 61L139 57L139 71L129 62L123 75L117 62L107 71L107 57L93 61L100 48L86 45L97 37L86 29L100 26L93 13L107 17L107 3L117 12z" fill="#fff"/></svg></button>
```

```css
.it-ballon { --on: #ee2f66; } .it-ballon .it__piste { transition: fill .3s; } .it-ballon[data-joue=on] .it__piste { transition-delay: 1s; }
.it-ballon__un { transform-origin: 37px 72px; } .it-ballon__deux { transform-origin: 123px 72px; scale: 0; } .it-ballon__clac { transform-origin: 123px 37px; scale: 0; }
.it-ballon[aria-checked=true] .it-ballon__un { scale: 0; } .it-ballon[aria-checked=true] .it-ballon__deux { scale: 1; }
.it-ballon[data-joue=on] .it-ballon__un { animation: it-envol 1.05s linear; } .it-ballon[data-joue=on] .it-ballon__deux { animation: it-gonfle .5s var(--it-ressort) 1s backwards; }
.it-ballon[data-joue=off] .it-ballon__clac { animation: it-clac .3s ease-out; } .it-ballon[data-joue=off] .it-ballon__un { animation: it-gonfle .5s var(--it-ressort) .25s backwards; }
@keyframes it-gonfle { from { scale: 0; } }
@keyframes it-clac { 0% { scale: .6; } 50% { scale: 1.15; opacity: 1; } 100% { scale: 1.3; opacity: 0; } }
@keyframes it-envol { 0% { translate: 0; scale: 1; } 15% { translate: 40px -40px; scale: .72; rotate: 60deg; } 35% { translate: 20px -95px; scale: .55; rotate: -90deg; } 55% { translate: -50px -50px; scale: .42; rotate: -200deg; } 72% { translate: 10px 40px; scale: .34; rotate: -310deg; } 88% { translate: 100px 20px; scale: .26; rotate: -400deg; } 100% { translate: 86px 0; scale: .12; rotate: -360deg; } }
```

```css demo
.stage { background: #ffcfdb; }
```

**Pièges** : le ballon sort de la piste : aucun parent en `overflow: hidden`. L'éclatement surprend, éviter d'y ajouter un son sans réglage pour le couper.
