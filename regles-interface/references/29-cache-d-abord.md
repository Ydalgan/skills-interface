# 29. Cache d'abord

**Essayer** : ferme puis rouvre l'application.

**Tags** : performance, chargement

**Quand** : écran que l'on consulte souvent et qui change peu : commandes, messages, agenda, tableau de bord.

**À dire à Claude** : « cache d'abord : affiche la dernière version connue, puis mets à jour derrière » (en anglais, *stale-while-revalidate*).

**Règle** : à l'ouverture, montrer tout de suite ce que l'on avait la dernière fois, avec la mention « Dernière visite ». Demander la suite en arrière-plan, puis remplacer sur place et écrire « À jour ». L'écran n'est jamais vide.

```html
<div class="fx-cache demo-boite">
  <p><b>Commandes</b><span role="status"></span></p><ul></ul>
  <button class="fx-focus" type="button">Fermer et rouvrir</button>
</div>
```

```css
.fx-cache [role=status]::before { content: "● "; color: #a86500; } .fx-cache [role=status].est-a-jour::before { color: #12703f; }
```

```js
// lire et garder : la mémoire de l'appareil (voir REGLE-18). chercher : la demande au serveur.
async function cacheDAbord({ lire, garder, chercher, afficher, dire }) {
  const ancien = lire();
  if (ancien) { afficher(ancien); dire('Dernière visite'); }
  try {
    const neuf = await chercher();
    if (JSON.stringify(neuf) !== JSON.stringify(ancien)) { afficher(neuf); garder(neuf); }
    dire('À jour', true);
  } catch { dire(ancien ? 'Hors ligne, dernière visite' : 'Chargement impossible'); }
}
```

```css demo
.fx-cache { width: min(300px, 100%); transition: opacity .2s; } .fx-cache.est-ferme { opacity: 0; } .fx-cache p { display: flex; justify-content: space-between; margin: 0; } .fx-cache p span { font-size: 14px; }
.fx-cache ul { height: 126px; margin: 8px 0; padding: 0; list-style: none; } .fx-cache li { display: flex; align-items: center; height: 42px; border-top: 1px solid #e3e6eb; }
.fx-cache button { width: 100%; min-height: 44px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-cache'), liste = el.querySelector('ul'), statut = el.querySelector('[role=status]'), suite = ['Commande expédiée', 'Facture payée', 'Nouveau message', 'Colis livré', 'Avis reçu'];
  let garde = suite.slice(0, 3), n = 0;
  const ouvrir = () => cacheDAbord({ lire: () => garde, garder: v => { garde = v; }, chercher: () => new Promise(r => setTimeout(() => { n++; r([0, 1, 2].map(i => suite[(i - n % 5 + 5) % 5])); }, 1400)),
    afficher: l => liste.replaceChildren(...l.map(t => Object.assign(document.createElement('li'), { textContent: t }))), dire: (t, ok = false) => { statut.textContent = t; statut.classList.toggle('est-a-jour', ok); } });
  el.querySelector('button').addEventListener('click', () => { el.classList.add('est-ferme'); setTimeout(() => { liste.replaceChildren(); el.classList.remove('est-ferme'); ouvrir(); }, 450); });
  ouvrir();
})();
```

**Pièges** : dire l'âge de ce qui est affiché quand il compte : un stock, un prix, un solde. Ne pas remplacer une ligne que l'on est en train de toucher : proposer « 2 nouveautés » en haut de liste. Effacer cette mémoire à la déconnexion.
