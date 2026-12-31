# 56. Ruban de satin

**Essayer** : touche l'interrupteur.

**Tags** : interrupteur, couleur

**Quand** : passer d'une ambiance à l'autre : couleur, thème, offre, avant et après.

**À dire à Claude** : « twist toggle », la piste se retourne comme un ruban de satin.

**Mouvement mesuré** : la torsion part du bouton et traverse la piste en 0,7 s : elle se pince, montre l'autre face, puis se remet à plat.

```html
<button class="it it-ruban" type="button" role="switch" aria-checked="false" aria-label="Ambiance soirée"><span class="it-ruban__piste"></span><i></i></button>
```

```css
@property --f { syntax: '<number>'; inherits: true; initial-value: 0; }
.it-ruban__piste { display: flex; width: 100%; height: 100%; border-radius: 99px; background: #0a4a42; overflow: hidden; }
.it-ruban s { --f: 0; flex: 1; position: relative; margin-right: -.6px; background: #dcd7cc; scale: 1 max(1 - 2 * var(--f), 2 * var(--f) - 1); filter: brightness(calc(.62 + .38 * max(1 - 2 * var(--f), 2 * var(--f) - 1))); transition: --f .45s ease-in-out calc((36 - var(--i)) * 9ms); }
.it-ruban s::after { content: ""; position: absolute; inset: 0; background: color-mix(in srgb, #f0388c calc(var(--i) * 2.8%), #ff9a45); opacity: clamp(0, (var(--f) - .5) * 1000, 1); }
.it-ruban[aria-checked=true] s { --f: 1; transition-delay: calc(var(--i) * 9ms); }
.it-ruban i { position: absolute; top: 8px; left: 8px; width: 65px; height: 65px; border-radius: 50%; background: radial-gradient(circle, #d8d5cf 0 11%, #fff 13%); box-shadow: 0 3px 8px #0004; transition: translate .6s var(--it-doux); } .it-ruban[aria-checked=true] i { translate: 95px; }
```

```js
function initRuban(root = document) {
  root.querySelectorAll('.it-ruban__piste').forEach(p => p.append(...Array.from({ length: 36 }, (_, i) => { const s = document.createElement('s'); s.style.setProperty('--i', i); return s; })));
}
```

```css demo
.stage { background: #1f8474; }
```

**Pièges** : `@property` demande un navigateur récent ; sans lui, la couleur change d'un coup. Garder deux faces bien différentes, en clarté et pas seulement en teinte.
