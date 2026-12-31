# 24. Alignement optique

**Essayer** : décoche la règle et suis des yeux le bord gauche.

**Tags** : mise en page, icône

**Quand** : citation en grand, menu avec une ligne active, liste avec icônes. Un alignement exact au pixel peut paraître faux à l'œil.

**Règle** : le guillemet d'une citation sort dans la marge, pour que toutes les lignes commencent au même bord. Le fond de la ligne active déborde, pour que son texte reste aligné avec celui des autres lignes et ne saute pas de côté.

**À dire à Claude** : « alignement optique ». Pour le triangle d'un bouton lecture, voir REGLE-39.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <div class="demo-boite fx-optique" data-classe="fx-optique">
    <nav aria-label="Dossiers"><button type="button">Accueil</button><button type="button" aria-current="page">Messages</button><button type="button">Fichiers</button></nav>
    <blockquote>« Pas un pixel de travers. »</blockquote>
  </div>
</div>
```

```css
.fx-optique nav button { margin-inline: -12px; padding-inline: 12px; } /* le fond déborde, le texte ne bouge pas */
.fx-optique blockquote { text-indent: -.72em; }                         /* largeur du guillemet et de son espace */
@supports (hanging-punctuation: first) { .fx-optique blockquote.fx-serie { text-indent: 0; hanging-punctuation: first; } } /* Safari, guillemets “ ” */
```

```js
function initDossiers(root = document) {
  root.querySelectorAll('.fx-optique nav').forEach(nav => nav.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (b) nav.querySelectorAll('button').forEach(x => (x === b ? x.setAttribute('aria-current', 'page') : x.removeAttribute('aria-current')));
  }));
}
```

```css demo
.demo-essai .demo-boite { display: grid; gap: 14px; padding: 14px 30px; height: 212px; align-content: center; background: linear-gradient(90deg, transparent 29px, #e0218a66 29px 30px, transparent 30px) #fff; }
nav { display: grid; } nav button { min-height: 38px; border: 0; border-radius: 9px; background: none; color: #16181d; font: inherit; text-align: left; cursor: pointer; } nav [aria-current] { background: #1f66c1; color: #fff; }
.demo-boite:not(.fx-optique) nav button { padding: 0; } .demo-boite:not(.fx-optique) nav [aria-current] { padding-left: 12px; }
blockquote { margin: 0; font: 700 25px/1.15 Georgia, serif; }
```

**Pièges** : garder assez de marge pour ce qui déborde, sinon le guillemet est coupé sur téléphone. La valeur du retrait dépend de la police : la régler à l'œil. Un triangle « lecture » dans un rond se décale aussi d'un ou deux pixels vers la droite.
