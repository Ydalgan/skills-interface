# 15. Annuler plutôt que confirmer

**Essayer** : supprime une ligne, puis annule.

**Tags** : confirmation, erreur

**Quand** : suppression, archivage, envoi d'un message : des gestes fréquents et presque toujours voulus. À force de lire « Êtes-vous sûr ? », on répond « Oui » sans regarder.

**Règle** : agir tout de suite à l'écran, montrer « Message supprimé » avec un bouton « Annuler » pendant 6 secondes, et n'envoyer la demande au serveur qu'à la fin du délai.

```html
<div class="fx-defaire">
  <ul><li><span>Devis Studio Nova</span><button type="button">Supprimer</button></li><li><span>Facture Atelier Lune</span><button type="button">Supprimer</button></li><li><span>Relance Garage Petit</span><button type="button">Supprimer</button></li></ul>
  <div class="fx-defaire__note" hidden><span role="status"></span><button type="button">Annuler</button></div>
</div>
```

```css
.fx-defaire__note { display: flex; align-items: center; justify-content: space-between; min-height: 48px; padding: 0 6px 0 14px; border-radius: 12px; background: #16181d; color: #fff; }
.fx-defaire__note[hidden] { display: none; }
.fx-defaire button { min-height: 40px; padding: 0 10px; border: 0; border-radius: 8px; background: none; color: inherit; font: inherit; font-weight: 600; text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
```

```js
// Une seule action en attente : la suivante valide la précédente.
function avecAnnulation(note, duree = 6000) {
  const texte = note.querySelector('[role=status]'), bouton = note.querySelector('button');
  let attente = null, minuterie;
  const finir = () => { clearTimeout(minuterie); const a = attente; attente = null; note.hidden = true; return a; };
  const valider = () => finir()?.envoyer();
  bouton.addEventListener('click', () => finir()?.annuler());
  const lancer = () => { minuterie = setTimeout(valider, duree); };
  ['pointerenter', 'focusin'].forEach(t => note.addEventListener(t, () => clearTimeout(minuterie))); // on lit, on hésite : le temps s'arrête
  ['pointerleave', 'focusout'].forEach(t => note.addEventListener(t, () => { if (attente) { clearTimeout(minuterie); lancer(); } }));
  addEventListener('pagehide', valider); // l'utilisateur s'en va : l'action reste faite
  return ({ message, faire, annuler, envoyer }) => { valider(); faire(); attente = { annuler, envoyer }; note.hidden = false; texte.textContent = message; lancer(); };
}
```

```css demo
.fx-defaire { width: min(300px, 100%); height: 216px; display: grid; align-content: space-between; }
.fx-defaire ul { margin: 0; padding: 4px 6px 4px 14px; border-radius: 14px; background: #fff; color: #16181d; list-style: none; font-size: 15px; }
.fx-defaire li { display: flex; align-items: center; justify-content: space-between; min-height: 48px; } .fx-defaire li[hidden] { display: none; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-defaire'), agir = avecAnnulation(el.querySelector('.fx-defaire__note'));
  el.querySelectorAll('li').forEach(li => li.querySelector('button').addEventListener('click', () => agir({
    message: 'Supprimé', faire: () => { li.hidden = true; }, annuler: () => { li.hidden = false; li.querySelector('button').focus(); }, envoyer: () => setTimeout(() => { li.hidden = false; }, 1500),
  })));
})();
```

**Pièges** : garder une vraie confirmation, qui nomme l'objet, pour ce qui ne se rattrape pas : paiement, compte entier, données partagées. Si l'envoi échoue après le délai, remettre la ligne et le dire. Avec `pagehide`, utiliser `fetch(…, { keepalive: true })`, sinon la demande est coupée. Pour un geste volontaire, voir ANIM-02.
