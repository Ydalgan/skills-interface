# 55. Tortue

**Essayer** : touche la carapace et laisse-lui le temps.

**Tags** : interrupteur, ludique

**Quand** : appli pour enfants, page 404, mode tranquille, « prendre son temps ».

**À dire à Claude** : « tortoise toggle », la carapace devient une tortue qui traverse.

**Mouvement mesuré** : pattes et tête sortent, la tortue avance par à-coups pendant 1,3 s, l'herbe pousse derrière elle et la fraise disparaît à l'arrivée. Au retour elle rentre dans sa carapace et glisse d'un trait.

```html
<button class="it it-tortue" type="button" role="switch" aria-checked="false" aria-label="Mode tranquille"><svg viewBox="0 0 160 74" aria-hidden="true"><defs><clipPath id="it-t-p"><rect width="160" height="74" rx="37"/></clipPath><clipPath id="it-t-h"><rect class="it-tortue__pousse" width="160" height="74"/></clipPath></defs><rect class="it__piste" width="160" height="74" rx="37"/><g class="it-tortue__fraise"><path d="M124 31c8-3 13 3 8 11-3 5-6 7-8 7s-5-2-8-7c-5-8 0-14 8-11z" fill="#e8344e"/><path d="M117 30l7 3 7-3-3-4h-8z" fill="#3f9a4a"/></g><g clip-path="url(#it-t-p)"><g clip-path="url(#it-t-h)"><path d="M0 0h160v74H0z" fill="#9adb7a"/><g transform="translate(18 26)"><circle r="3.6" fill="#fff"/><circle r="1.4" fill="#ffc83d"/></g><g transform="translate(34 54)"><circle r="3.6" fill="#fff"/><circle r="1.4" fill="#ffc83d"/></g><g transform="translate(46 18)"><circle r="3.6" fill="#fff"/><circle r="1.4" fill="#ffc83d"/></g><g transform="translate(60 42)"><circle r="3.6" fill="#fff"/><circle r="1.4" fill="#ffc83d"/></g><g transform="translate(76 58)"><circle r="3.6" fill="#fff"/><circle r="1.4" fill="#ffc83d"/></g><g transform="translate(86 22)"><circle r="3.6" fill="#fff"/><circle r="1.4" fill="#ffc83d"/></g><g transform="translate(100 46)"><circle r="3.6" fill="#fff"/><circle r="1.4" fill="#ffc83d"/></g></g></g><g class="it__bouton"><g class="it-tortue__corps" fill="#6fb466"><ellipse cx="74" cy="37" rx="11" ry="9"/><ellipse cx="55" cy="12" rx="9" ry="7" transform="rotate(-40 55 12)"/><ellipse cx="55" cy="62" rx="9" ry="7" transform="rotate(40 55 62)"/><ellipse cx="17" cy="13" rx="8" ry="6" transform="rotate(40 17 13)"/><ellipse cx="17" cy="61" rx="8" ry="6" transform="rotate(-40 17 61)"/><path d="M8 33l-9 4 9 4z"/><circle cx="78" cy="33" r="1.7" fill="#14301a"/><circle cx="78" cy="41" r="1.7" fill="#14301a"/></g><circle class="it-tortue__dos" cx="37" cy="37" r="29"/><path d="M37 20l14 8v18l-14 8-14-8V28zM37 20V8M51 28l11-6M51 46l11 6M37 54v12M23 46l-11 6M23 28l-11-6" fill="none" stroke="#0003" stroke-width="3" stroke-linejoin="round"/></g></svg></button>
```

```css
.it-tortue { --on: #cfccc4; } .it-tortue .it__bouton { transition: translate .45s cubic-bezier(.4, 0, .2, 1) .15s; } .it-tortue[aria-checked=true] .it__bouton { translate: 80px; transition: translate 1.3s var(--it-tortue) .25s; }
.it-tortue { --it-tortue: linear(0, .02, .18, .2, .22, .38, .4, .42, .58, .6, .62, .8, .82, .84, .98, 1); }
.it-tortue__corps { transform-origin: 37px 37px; scale: .4; transition: scale .2s; } .it-tortue[aria-checked=true] .it-tortue__corps { scale: 1; transition: scale .35s var(--it-ressort); }
.it-tortue__dos { fill: #a59f92; transition: fill .3s; } .it-tortue[aria-checked=true] .it-tortue__dos { fill: #4d9b7c; }
.it-tortue__pousse { scale: 0 1; transition: scale .45s .15s; } .it-tortue[aria-checked=true] .it-tortue__pousse { scale: 1; transition: scale 1.5s linear .3s; }
.it-tortue__fraise { transition: opacity .2s .5s; } .it-tortue[aria-checked=true] .it-tortue__fraise { opacity: 0; transition: opacity .15s 1s; }
```

```css demo
.stage { background: #ffb796; }
```

**Pièges** : le réglage s'applique au toucher, pas à l'arrivée de la tortue. Au-delà d'une seconde, réserver à un endroit où l'on a envie de regarder.
