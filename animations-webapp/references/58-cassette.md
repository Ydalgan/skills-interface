# 58. Cassette

**Essayer** : touche la cassette.

**Tags** : interrupteur, ludique

**Quand** : musique, dictée, enregistrement, sauvegarde, retour en arrière.

**À dire à Claude** : « rewind toggle », la bande passe d'une bobine à l'autre.

**Mouvement mesuré** : les bobines tournent, celle de gauche se vide pendant que celle de droite se remplit, en 0,7 s ; la piste passe au bleu nuit.

```html
<button class="it it-cassette" type="button" role="switch" aria-checked="false" aria-label="Enregistrer"><svg viewBox="0 0 160 74" aria-hidden="true"><rect class="it__piste" width="160" height="74" rx="37"/><path class="it-cassette__bande" d="M36 57L82 64L126 50" fill="none" stroke-width="2.5"/><rect x="75" y="58" width="15" height="11" rx="2" class="it-cassette__tete"/><circle class="g" cx="37" cy="37" r="29"/><circle class="d" cx="123" cy="37" r="29"/><g class="it-cassette__axe" transform="translate(37 37)"><g><circle r="9" fill="#fff"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(0)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(60)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(120)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(180)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(240)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(300)"/></g></g><g class="it-cassette__axe" transform="translate(123 37)"><g><circle r="9" fill="#fff"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(0)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(60)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(120)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(180)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(240)"/><path d="M0 0V-7" stroke="#23283a" stroke-width="2.5" transform="rotate(300)"/></g></g></svg></button>
```

```css
.it-cassette { --on: #16355e; }
.it-cassette .g { fill: #8f8a80; transform-origin: 37px 37px; transition: scale .7s ease-in-out; } .it-cassette .d { fill: #ff6038; transform-origin: 123px 37px; scale: .45; transition: scale .7s ease-in-out; }
.it-cassette[aria-checked=true] .g { scale: .45; } .it-cassette[aria-checked=true] .d { scale: 1; }
.it-cassette__axe g { transition: rotate .8s ease-in-out; } .it-cassette[aria-checked=true] .it-cassette__axe g { rotate: 540deg; }
.it-cassette__bande { stroke: #ff6038; } .it-cassette__tete { fill: #6d685f; transition: fill .4s; } .it-cassette[aria-checked=true] .it-cassette__tete { fill: #fff; }
```

```css demo
.stage { background: #ffd9b3; }
```

**Pièges** : pendant un vrai enregistrement, faire tourner les bobines en continu et afficher la durée : l'interrupteur seul ne dit pas que cela tourne encore.
