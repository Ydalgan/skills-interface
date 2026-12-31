# 25. Solide sur téléphone

**Essayer** : décoche la règle, puis fais glisser l'écran vers la gauche.

**Tags** : tactile, mise en page

**Quand** : avant chaque mise en ligne, sur un écran de 320 à 375 px de large.

**Règle** : un bouton tient sur une ligne, quitte à passer sous son voisin. Rien ne fait défiler la page de côté : une longue adresse se coupe, une image ne dépasse pas. Un écran plein se mesure en `svh`, pas en `dvh` ni en `vh` : rien ne bouge quand la barre d'adresse se cache.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <div class="demo-tel" tabindex="0" role="group" aria-label="Écran de téléphone"><section class="fx-solide" data-classe="fx-solide"><h4>Moins de réunions</h4><div class="fx-solide__actions"><button type="button">Commencer l'essai</button><button type="button">Démo</button></div><p>À lire : <a href="#">fr.wikipedia.org/wiki/Loi_de_Parkinson_et_autres_lois</a></p></section></div>
</div>
```

```css
.fx-solide button { white-space: nowrap; }
.fx-solide__actions { display: flex; flex-wrap: wrap; gap: 8px; }
.fx-solide__actions > * { flex: 1 1 auto; }
.fx-solide a { overflow-wrap: anywhere; }
.fx-solide :is(img, video, svg) { max-width: 100%; height: auto; }
.fx-solide > * { min-width: 0; }
.fx-plein { min-height: 100vh; min-height: 100svh; } /* la première ligne sert aux vieux navigateurs */
```

```js
// À coller dans la console à 320 px de large : ce qui dépasse à droite.
function quiDepasse() {
  const bord = document.documentElement.clientWidth;
  return [...document.querySelectorAll('body *')].filter(el => el.getBoundingClientRect().right > bord + 1);
}
```

```css demo
.demo-tel { justify-self: center; width: 200px; height: 212px; border: 6px solid #16181d; border-radius: 26px; background: #fff; color: #16181d; overflow: auto; scrollbar-width: none; }
.demo-tel section { padding: 12px; } .demo-tel h4 { margin: 0 0 10px; font-size: 17px; line-height: 1.1; } .demo-tel p { margin: 10px 0 0; font-size: 14px; line-height: 1.35; } .demo-tel a { color: #1756a8; }
.demo-tel button { min-height: 44px; padding: 0 10px; border: 0; border-radius: 10px; background: #1f4fb8; color: #fff; font: inherit; font-size: 14px; font-weight: 600; } .demo-tel button + button { background: #e4e9f5; color: #16181d; }
.demo-tel section:not(.fx-solide) .fx-solide__actions { display: flex; gap: 8px; } .demo-tel section:not(.fx-solide) button { width: 78px; } .demo-tel section:not(.fx-solide) a { white-space: nowrap; }
```

```js demo
document.querySelector('.demo-tel a').addEventListener('click', e => e.preventDefault());
```

**Pièges** : `overflow-x: hidden` sur la page cache le défaut sans le réparer, et casse les éléments collants. Un bouton en `nowrap` avec un texte trop long déborde à son tour : raccourcir le texte d'abord. Un tableau large défile dans son propre cadre.
