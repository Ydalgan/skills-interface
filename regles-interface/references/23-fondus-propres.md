# 23. Fondus propres

**Essayer** : décoche la règle et regarde le haut de l'image et les pastilles.

**Tags** : image, couleur

**Quand** : texte sur une photo, image qui se fond dans la page, groupe d'avatars ou d'éléments superposés que l'on estompe.

**Règle** : un dégradé droit laisse une ligne visible à son début ; ajouter des étapes pour qu'il parte et arrive en douceur. Pour estomper des éléments qui se chevauchent, baisser l'opacité du groupe entier, pas de chacun, sinon on voit à travers.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <div class="demo-photo"><div class="demo-image fx-fondu" data-classe="fx-fondu"><b>L'automne en forêt</b></div></div>
  <div class="demo-equipe fx-groupe" data-classe="fx-groupe" role="img" aria-label="Huit personnes absentes"><i>LÉ</i><i>MO</i><i>AN</i><i>+5</i></div>
</div>
```

```css
/* Même départ et même arrivée qu'un dégradé droit, mais sans cassure. */
.fx-fondu { --fond: #fff6df; background-image: linear-gradient(var(--fond), color-mix(in srgb, var(--fond) 92%, transparent) 19%, color-mix(in srgb, var(--fond) 74%, transparent) 34%, color-mix(in srgb, var(--fond) 38%, transparent) 56%, color-mix(in srgb, var(--fond) 13%, transparent) 75%, color-mix(in srgb, var(--fond) 3%, transparent) 90%, transparent); background-size: 100% 75%; background-repeat: no-repeat; }
.fx-groupe { opacity: .45; }
```

```css demo
.demo-image { height: 134px; padding: 14px 16px; color: #3b2410; font-size: 18px; }
.demo-photo { border-radius: 14px; overflow: hidden; background: radial-gradient(circle at 18% 90%, #b5541c 0 26%, transparent 27%), radial-gradient(circle at 46% 100%, #d98324 0 32%, transparent 33%), radial-gradient(circle at 80% 84%, #8f3d16 0 30%, transparent 31%), #e0a03e; }
.demo-image:not(.fx-fondu) { background: linear-gradient(#fff6df 38%, transparent 62%); }
.demo-equipe { display: flex; justify-content: center; padding: 9px; } .demo-essai { padding: 0; }
.demo-equipe i { display: grid; place-items: center; width: 50px; height: 50px; margin: 0 -6px; border: 2px solid #fff; border-radius: 50%; background: #234e7a; color: #fff; font-style: normal; font-weight: 700; font-size: 14px; } .demo-equipe i:nth-child(2) { background: #7a2f4b; } .demo-equipe i:nth-child(3) { background: #24614c; } .demo-equipe i:nth-child(4) { background: #16181d; }
.demo-equipe:not(.fx-groupe) i { opacity: .45; }
```

**Pièges** : le texte sur l'image se juge à l'endroit le moins couvert par le dégradé. Une opacité baissée réduit aussi le contraste : un élément désactivé mais utile à lire garde un vrai texte à côté. Partir de la couleur exacte du fond, pas de `transparent` seul.
