# 49. Demi-tour

**Essayer** : touche l'interrupteur, puis encore.

**Tags** : interrupteur, ludique

**Quand** : réglage unique et mis en avant, page de présentation, accueil d'une petite appli ludique.

**À dire à Claude** : « half turn », tout l'interrupteur fait un demi-tour et NO devient ON.

**Mouvement mesuré** : un demi-tour complet en 0,5 s, toujours dans le même sens, avec un léger dépassement à l'arrivée. L'astuce : N et O se lisent pareil à l'envers.

```html
<button class="it it-tour" type="button" role="switch" aria-checked="false" aria-label="Notifications"><svg viewBox="0 0 160 74" aria-hidden="true"><rect class="it__piste" width="160" height="74" rx="37"/><circle cx="37" cy="37" r="31" fill="#fff"/><path d="M28 50V24l18 26V24" fill="none" stroke="#1d2b05" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><circle class="it-tour__o" cx="123" cy="37" r="11" fill="none" stroke-width="7"/></svg></button>
```

```css
.it-tour svg { transition: none; }
.it-tour[aria-checked=true] svg { rotate: 180deg; }
.it-tour[data-joue] svg { animation: it-tour .6s var(--it-ressort); }
.it-tour[data-joue=off] svg { --de: 180deg; --a: 360deg; }
.it-tour .it__piste { --on: #1d2b05; } .it-tour__o { stroke: #3a3a38; transition: stroke .3s; } .it-tour[aria-checked=true] .it-tour__o { stroke: #fff; }
@keyframes it-tour { from { rotate: var(--de, 0deg); } to { rotate: var(--a, 180deg); } }
```

```css demo
.stage { background: #f6f6f3; transition: background .4s; } .stage:has([aria-checked=true]) { background: #b2ea5a; }
```

**Pièges** : laisser de la place autour, l'interrupteur balaie un cercle de sa propre largeur. « NO » et « ON » sont anglais : ajouter l'état en toutes lettres à côté pour un public français.
