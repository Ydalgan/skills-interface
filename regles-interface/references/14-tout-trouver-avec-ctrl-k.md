# 14. Tout trouver avec Ctrl K

**Essayer** : ouvre la recherche, tape « devis », puis Entrée.

**Tags** : clavier, navigation

**Quand** : une application qui a plus d'une dizaine d'écrans, de clients ou d'actions. Une seule fenêtre pour aller quelque part ou lancer une action, sans quitter le clavier.

**Règle** : Ctrl K (⌘ K sur Mac) depuis partout, et un bouton visible pour ceux qui ne le savent pas. Actions et contenus dans la même liste, la première ligne déjà choisie, flèches pour changer, Entrée pour lancer, Échap pour fermer.

```html
<button class="fx-trouver fx-focus" type="button">Rechercher <kbd>Ctrl K</kbd></button>
<dialog class="fx-palette-k" aria-label="Recherche rapide">
  <input type="text" role="combobox" aria-expanded="true" aria-controls="k-liste" aria-autocomplete="list" placeholder="Aller à, créer, chercher" aria-label="Rechercher" autocomplete="off">
  <ul id="k-liste" role="listbox" aria-label="Résultats"></ul>
</dialog>
<p class="fx-trouver__suite" role="status"></p>
```

```css
.fx-trouver { display: flex; align-items: center; gap: 28px; min-height: 48px; padding: 0 12px 0 18px; border: 0; border-radius: 12px; background: #fff; color: #5b616c; font: inherit; cursor: pointer; }
.fx-trouver kbd { padding: 3px 8px; border-radius: 6px; background: #e8ebf0; color: #16181d; font: inherit; font-size: 13px; font-weight: 600; }
.fx-palette-k { width: min(420px, calc(100vw - 24px)); margin-top: min(12vh, 90px); padding: 8px; border: 0; border-radius: 16px; background: #fff; color: #16181d; box-shadow: 0 20px 50px rgb(0 0 0 / .35); }
.fx-palette-k::backdrop { background: rgb(0 0 0 / .4); }
.fx-palette-k input { width: 100%; min-height: 44px; padding: 0 10px; border: 0; outline: 0; font: inherit; font-size: 16px; }
.fx-palette-k ul { margin: 0; padding: 0; list-style: none; max-height: 45vh; overflow: auto; }
.fx-palette-k li { display: flex; justify-content: space-between; gap: 10px; padding: 9px 10px; border-radius: 8px; cursor: pointer; }
.fx-palette-k li small { color: #5b616c; } .fx-palette-k li[aria-selected=true] { background: #e4e9f2; }
```

```js
// entrees : [{ nom, type, lancer }]. Retourne une fonction pour ouvrir.
function paletteK(fenetre, entrees) {
  const champ = fenetre.querySelector('input'), liste = fenetre.querySelector('ul');
  const simple = t => t.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  let trouves = [], rang = 0;
  const choisir = i => {
    rang = (i + trouves.length) % (trouves.length || 1);
    [...liste.children].forEach((li, k) => li.setAttribute('aria-selected', k === rang));
    const li = trouves.length ? liste.children[rang] : null;
    li ? champ.setAttribute('aria-activedescendant', li.id) : champ.removeAttribute('aria-activedescendant');
    li?.scrollIntoView({ block: 'nearest' });
  };
  const chercher = () => {
    const mots = simple(champ.value).split(/\s+/).filter(Boolean);
    trouves = entrees.filter(e => mots.every(m => simple(e.nom + ' ' + e.type).includes(m))).slice(0, 8);
    liste.replaceChildren(...(trouves.length ? trouves : [{ nom: 'Rien de ce nom', type: '' }]).map((e, i) => {
      const li = Object.assign(document.createElement('li'), { id: 'k-' + i, textContent: e.nom });
      if (e.lancer) { li.setAttribute('role', 'option'); li.append(Object.assign(document.createElement('small'), { textContent: e.type })); li.addEventListener('click', () => lancer(i)); }
      return li;
    }));
    choisir(0);
  };
  const lancer = i => { const e = trouves[i]; if (!e) return; fenetre.close(); e.lancer(); };
  const ouvrir = () => { if (fenetre.open) return; champ.value = ''; fenetre.showModal(); chercher(); champ.focus(); };
  champ.addEventListener('input', chercher);
  champ.addEventListener('keydown', e => {
    if (e.isComposing) return;
    if (e.key === 'ArrowDown') choisir(rang + 1); else if (e.key === 'ArrowUp') choisir(rang - 1); else if (e.key === 'Enter') lancer(rang); else return;
    e.preventDefault();
  });
  fenetre.addEventListener('click', e => { if (e.target === fenetre) fenetre.close(); });
  document.addEventListener('keydown', e => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); fenetre.open ? fenetre.close() : ouvrir(); } });
  return ouvrir;
}
```

```js demo
(() => {
  const suite = document.querySelector('.fx-trouver__suite'), e = (nom, type) => ({ nom, type, lancer: () => { suite.textContent = `Ouvert : ${nom}`; } });
  const bouton = document.querySelector('.fx-trouver');
  if (/Mac|iP/.test(navigator.platform)) bouton.querySelector('kbd').textContent = '⌘ K';
  bouton.addEventListener('click', paletteK(document.querySelector('dialog'), [e('Créer un devis', 'Action'), e('Devis Studio Nova', 'Devis'), e('Clients', 'Page'), e('Atelier Lune', 'Client'), e('Réglages', 'Page')]));
})();
```

**Pièges** : la palette double la navigation, elle ne la remplace pas. Une action dangereuse y garde sa confirmation. Ne montrer que ce que la personne a le droit d'ouvrir. Dans Firefox, Ctrl K va à la barre de recherche : `preventDefault` est indispensable.
