# 60. Ressort

**Essayer** : touche l'interrupteur.

**Tags** : interrupteur, ludique, couleur

**Quand** : son, couleurs, effets, mode fête.

**À dire à Claude** : « coil toggle », le bouton est un ressort qui saute d'un côté à l'autre, comme un slinky.

**Mouvement mesuré** : les anneaux partent l'un après l'autre, à 35 ms d'écart, en suivant le même arc. À l'arrivée, ils se rangent en cible multicolore.

```html
<button class="it it-ressort" type="button" role="switch" aria-checked="false" aria-label="Effets sonores"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></button>
```

```css
.it-ressort { background: #d6d3cc; transition: background .3s .15s; } .it-ressort[aria-checked=true] { background: #1b2160; }
.it-ressort i { --i: 0; --t: calc(66px - var(--i) * 9px); position: absolute; left: calc(40.5px - var(--t) / 2); top: calc(40.5px - var(--t) / 2); width: var(--t); height: var(--t); border: 5px solid #fff; border-radius: 50%; transition: translate .55s ease-in-out calc(var(--i) * 35ms), border-color .4s calc(var(--i) * 35ms); }
.it-ressort i:nth-child(2) { --i: 1; } .it-ressort i:nth-child(3) { --i: 2; } .it-ressort i:nth-child(4) { --i: 3; } .it-ressort i:nth-child(5) { --i: 4; } .it-ressort i:nth-child(6) { --i: 5; } .it-ressort i:nth-child(7) { --i: 6; }
.it-ressort[aria-checked=true] i { translate: 95px; border-color: hsl(calc(265 - var(--i) * 42) 85% 62%); }
.it-ressort[data-joue] i { animation: it-saut .55s calc(var(--i) * 35ms); }
@keyframes it-saut { 0% { transform: none; animation-timing-function: cubic-bezier(.2, .7, .4, 1); } 50% { transform: translateY(-78px); animation-timing-function: cubic-bezier(.6, 0, .8, .3); } 100% { transform: none; } }
```

```css demo
.stage { background: #8f9dfb; padding-top: 60px; }
```

**Pièges** : prévoir 80 px libres au-dessus. La cible multicolore attire beaucoup l'œil : un seul par page.
