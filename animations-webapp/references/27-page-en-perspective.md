# 27. Page en perspective

**Essayer** : fais défiler à l'intérieur du cadre.

**Tags** : 3D, haut de page, image

**Quand** : annonce de nouveautés, frise, présentation d'une gamme. Pas pour une page que l'on doit lire ou remplir.

**Mouvement mesuré** : la page est couchée comme une piste qui part vers l'horizon. Le défilement fait avancer au-dessus d'elle ; les sections arrivent par le bas en grand et s'éloignent en rapetissant.

```html
<div class="fx-view" tabindex="0" role="region" aria-label="Nouveautés en perspective">
  <div class="fx-fly"><div class="fx-fly__vue"><div class="fx-fly__piste">
    <section><h3>Printemps</h3><p>Nouveau planning</p></section><section><h3>Été</h3><p>Partage de photos</p></section><section><h3>Automne</h3><p>Suivi des comptes</p></section><section><h3>Hiver</h3><p>Bilan de l'année</p></section>
  </div></div></div>
</div>
```

```css
.fx-fly { height: 1100px; }
.fx-fly__vue { position: sticky; top: 0; height: 250px; overflow: hidden; perspective: 260px; perspective-origin: 50% 0; background: #0b0d14; }
.fx-fly__piste { position: absolute; left: 14%; right: 14%; bottom: 0; transform-origin: 50% 100%; transform: rotateX(48deg) translateY(var(--y, 0px)); will-change: transform; }
.fx-fly section { height: 210px; padding: 24px; background: #1d35d6; color: #fff; border-bottom: 1px solid #ffffff55; }
.fx-fly section:nth-child(even) { background: #7a1fb8; }
.fx-fly h3 { margin: 0; font-size: 34px; line-height: 1.1; } .fx-fly p { margin: 8px 0 0; font-size: 18px; }
@media (prefers-reduced-motion: reduce) { .fx-fly { height: auto; } .fx-fly__vue { position: static; height: auto; perspective: none; } .fx-fly__piste { position: static; transform: none; } }
```

```js
function initFly(root = document) {
  if (fxReduced()) return; // la page reste à plat et se lit normalement
  root.querySelectorAll('.fx-fly').forEach(el => {
    const piste = el.querySelector('.fx-fly__piste'), vue = el.querySelector('.fx-fly__vue');
    fxScroll(el, p => piste.style.setProperty('--y', `${(1 - p) * (piste.offsetHeight - vue.clientHeight * .55)}px`));
  });
}
```

**Pièges** : garder le texte grand et court, il devient illisible au loin. Avec « réduire les animations », la page s'affiche à plat. Sur une vraie page, remplacer 250 px par `100vh` et adapter la hauteur totale à la quantité de contenu.
