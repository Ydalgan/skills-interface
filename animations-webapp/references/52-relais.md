# 52. Relais

**Essayer** : touche l'interrupteur, puis encore.

**Tags** : interrupteur, ludique

**Quand** : réglage qui met en route autre chose : synchroniser, partager, enchaîner.

**À dire à Claude** : « pass it on », un bouton s'arrête, le suivant part, comme un pendule de Newton.

**Mouvement mesuré** : le premier rond file et frappe ses voisins, qui ne bougent pas ; celui du bout part à sa place. 0,16 s pour le choc, 0,3 s pour l'arrivée.

```html
<button class="it it-relais" type="button" role="switch" aria-checked="false" aria-label="Synchroniser"><svg viewBox="0 0 208 56" aria-hidden="true"><rect class="it__piste" width="208" height="56" rx="28"/><circle class="un" cx="28" cy="28" r="20"/><circle class="fixe" cx="100" cy="28" r="20"/><circle class="bout" cx="140" cy="28" r="20"/></svg></button>
```

```css
.it-relais { --on: #04305c; width: 208px; height: 56px; }
.it-relais circle { fill: #fff; } .it-relais .fixe { opacity: .4; }
.it-relais .un { transition: translate .3s cubic-bezier(.2, .8, .3, 1.15) .16s, opacity .1s .16s; }
.it-relais .bout { opacity: .4; transition: translate .16s ease-in, opacity .1s .16s; }
.it-relais[aria-checked=true] .un { translate: 32px; opacity: .4; transition: translate .16s ease-in, opacity .1s .16s; }
.it-relais[aria-checked=true] .bout { translate: 40px; opacity: 1; transition: translate .3s cubic-bezier(.2, .8, .3, 1.15) .16s, opacity .1s .16s; }
```

```css demo
.stage { background: #f6f6f3; transition: background .4s; } .stage:has([aria-checked=true]) { background: #72b8ff; }
```

**Pièges** : plus large qu'un interrupteur ordinaire : prévoir la place sur téléphone. Les ronds pâles peuvent faire croire à plusieurs choix ; l'état écrit à côté lève le doute.
