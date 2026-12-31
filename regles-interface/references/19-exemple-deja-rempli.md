# 19. Exemple déjà rempli

**Essayer** : décoche la règle pour voir l'écran vide habituel, puis utilise l'exemple.

**Tags** : liste, texte

**Quand** : premier lancement, liste vide, nouveau projet. « Rien à voir ici » n'apprend rien ; un exemple montre tout de suite à quoi sert la page.

**Règle** : remplir avec un cas réaliste, marqué « Exemple », que l'on peut modifier ou retirer en un geste. Une seule action principale à côté : créer le vrai.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <div class="demo-boite demo-avant fx-vide"><b>Aucun projet</b><p>Rien à voir ici pour l'instant.</p></div>
  <div class="demo-boite demo-apres">
    <div class="fx-exemple"><p><b>Refonte du site</b><span class="fx-exemple__marque">Exemple</span></p>
      <label><input type="checkbox" checked> Brief</label><label><input type="checkbox"> Maquettes</label><label><input type="checkbox"> Livraison</label>
      <div class="fx-exemple__actions"><button class="fx-focus" type="button" data-garder>Partir de l'exemple</button><button class="fx-focus" type="button" data-retirer>Retirer</button></div></div>
    <div class="fx-vide" hidden><b>À toi de jouer</b><button class="fx-focus" type="button" data-revoir>Revoir l'exemple</button></div>
  </div>
</div>
```

```css
.fx-exemple__marque { padding: 2px 9px; border: 1.5px dashed #5b616c; border-radius: 7px; font-size: 13px; font-weight: 600; }
```

```js
function initExemple(root = document) {
  root.querySelectorAll('.fx-exemple').forEach(ex => {
    const vide = ex.nextElementSibling, marque = ex.querySelector('.fx-exemple__marque'), actions = ex.querySelector('.fx-exemple__actions');
    ex.querySelector('[data-garder]').addEventListener('click', () => { marque.hidden = actions.hidden = true; ex.dispatchEvent(new CustomEvent('fx:garder', { bubbles: true })); }); // il devient un vrai projet
    ex.querySelector('[data-retirer]').addEventListener('click', () => { ex.hidden = true; vide.hidden = false; vide.querySelector('button').focus(); });
    vide.querySelector('button').addEventListener('click', () => { ex.hidden = false; vide.hidden = true; });
  });
}
```

```css demo
.demo-essai .demo-boite { height: 212px; } .fx-exemple [hidden], .fx-vide[hidden], .fx-exemple[hidden] { display: none !important; }
.fx-exemple { display: grid; gap: 4px; } .fx-exemple p { display: flex; justify-content: space-between; align-items: center; margin: 0; }
.fx-exemple label { display: flex; align-items: center; gap: 8px; min-height: 32px; font-size: 15px; } .fx-exemple__actions { display: flex; gap: 8px; margin-top: 6px; }
.fx-vide { display: grid; place-content: center; justify-items: center; gap: 10px; height: 100%; text-align: center; } .fx-vide p { margin: 0; }
.demo-essai button { min-height: 44px; padding: 0 12px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-size: 14px; font-weight: 600; cursor: pointer; } .demo-essai [data-retirer] { background: #e8ebf0; color: #16181d; }
```

**Pièges** : l'exemple ne compte jamais dans les totaux, les exports ou les envois. Une fois retiré, il ne revient pas tout seul. Une liste vide parce que la recherche ne donne rien est un autre cas : proposer d'effacer le filtre.
