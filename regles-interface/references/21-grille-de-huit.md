# 21. Grille de 8

**Essayer** : décoche la règle, puis affiche la grille.

**Tags** : mise en page

**Quand** : dès la première mise en page, et chaque fois qu'un écran paraît « presque bien » sans que l'on sache dire pourquoi.

**Règle** : toutes les marges et tous les écarts sont des multiples de 8 (4 pour les petits détails). 24 sur les bords, 16 entre les blocs, 8 à l'intérieur d'un groupe. L'écart dans un groupe reste plus petit que l'écart entre deux groupes.

**Moins de lignes** : aligner les bords gauches sur une ou deux verticales pour toute la carte. Un seul bord décalé suffit à donner l'impression que quelque chose cloche.

```html
<div class="demo-essai"><div class="demo-cases"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label><label class="demo-grille"><input type="checkbox"> Grille</label></div>
  <article class="fx-huit" data-classe="fx-huit"><i></i><h4>Version 2.4</h4><p>Disponible aujourd'hui</p><ul><li>Travail hors ligne</li><li>38 corrections</li></ul><button type="button">Mettre à jour</button></article>
</div>
```

```css
:root { --e1: 4px; --e2: 8px; --e3: 16px; --e4: 24px; }
.fx-huit { display: flex; flex-direction: column; align-items: flex-start; gap: var(--e3); padding: var(--e4); }
.fx-huit :is(h4, p, ul, li) { margin: 0; padding: 0; }
.fx-huit h4 + p { margin-top: calc(var(--e2) * -1); }
.fx-huit ul { display: grid; gap: var(--e2); list-style: none; }
```

```js
// À coller dans la console : liste les marges et écarts qui sortent de la grille.
function horsGrille(racine = document.body, pas = 4) {
  const cotes = ['marginTop', 'marginBottom', 'paddingTop', 'paddingRight', 'paddingBottom', 'paddingLeft', 'rowGap', 'columnGap'];
  return [...racine.querySelectorAll('*')].flatMap(el => {
    const style = getComputedStyle(el);
    return cotes.filter(c => parseFloat(style[c]) % pas).map(c => ({ el, cote: c, valeur: style[c] }));
  });
}
```

```css demo
.demo-cases { display: flex; justify-content: center; gap: 18px; } .demo-grille { display: flex; align-items: center; gap: 8px; font-size: 14px; font-weight: 600; } .demo-grille input { width: 20px; height: 20px; margin: 0; }
article { position: relative; border-radius: 16px; background: #fff; color: #16181d; font-size: 14px; line-height: 16px; height: 216px; overflow: hidden; } article h4 { font-size: 20px; line-height: 24px; }
article > i { display: none; position: absolute; inset: 0; background: repeating-linear-gradient(#e0218a38 0 1px, transparent 1px 8px), repeating-linear-gradient(90deg, #e0218a38 0 1px, transparent 1px 8px); } .demo-essai:has(.demo-grille input:checked) article > i { display: block; }
article button { flex: none; height: 40px; padding: 0 16px; border: 0; border-radius: 8px; background: #16181d; color: #fff; font: inherit; font-weight: 600; }
article:not(.fx-huit) { padding: 19px 13px 11px 21px; } article:not(.fx-huit) h4 { margin: 0 0 3px 5px; } article:not(.fx-huit) p { margin: 0 0 21px; } article:not(.fx-huit) ul { margin: 0 0 13px 9px; padding: 0; list-style: none; } article:not(.fx-huit) li { margin-bottom: 11px; } article:not(.fx-huit) button { margin-left: 14px; }
```

**Pièges** : ce sont les espaces qui suivent la grille, pas forcément la hauteur des textes. Reprendre l'échelle du projet si elle existe, même avec d'autres valeurs : la constance compte plus que le chiffre 8.
