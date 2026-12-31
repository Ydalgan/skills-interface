# 02. Test des yeux plissés

**Essayer** : clique sur « Plisser les yeux » et compare.

**Tags** : bouton, mise en page

**Quand** : relire un écran avant de le livrer, surtout une page d'accueil ou un formulaire.

**Règle** : écran flouté, on ne doit remarquer qu'une seule chose, l'action principale. Si plusieurs taches se disputent le regard, retirer de la couleur ou du poids aux autres.

```html
<div class="fx-squint">
  <div class="demo-duo"><div><b>Avant</b><u style="background:#7c4dff"></u><u style="background:#ff2d78"></u><u style="background:#22c55e"></u><u style="background:#06b6d4"></u><u style="background:#f59e0b"></u></div><div><b>Après</b><u></u><u></u><u></u><u></u><u style="background:#ff5a1f"></u></div></div>
  <button class="fx-squint__btn fx-focus" type="button" aria-pressed="false">Plisser les yeux</button>
</div>
```

```css
.is-squint { filter: blur(9px); transition: filter .25s; }
```

```css demo
.fx-squint { display: grid; justify-items: center; gap: 12px; width: min(360px, 100%); }
.fx-squint .demo-duo { transition: filter .25s; }
.fx-squint .demo-duo > div { min-height: 0; }
.fx-squint u { height: 20px; border-radius: 6px; background: #ececef; }
.fx-squint__btn { min-height: 44px; padding: 0 20px; border: 0; border-radius: 22px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
```

```js
// À coller aussi dans la console d'une vraie page : document.body.classList.toggle('is-squint')
function initSquint(root = document) {
  root.querySelectorAll('.fx-squint').forEach(el => {
    const btn = el.querySelector('.fx-squint__btn');
    btn.addEventListener('click', () => btn.setAttribute('aria-pressed', el.firstElementChild.classList.toggle('is-squint')));
  });
}
```

**Pièges** : pour Claude, faire une capture de l'écran flouté et nommer ce qui ressort. Le test juge la hiérarchie, pas la lisibilité : contrôler les contrastes séparément. Ne pas livrer la classe `is-squint` en production.
