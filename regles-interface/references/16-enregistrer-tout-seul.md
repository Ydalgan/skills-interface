# 16. Enregistrer tout seul

**Essayer** : écris dans la note et attends une seconde. Coche « Couper le réseau » pour voir l'échec.

**Tags** : formulaire

**Quand** : note, fiche, brouillon, réglages : tout ce que l'on modifie longtemps. Personne ne devrait perdre un texte parce qu'il a oublié un bouton.

**Règle** : enregistrer 0,8 s après la dernière frappe et en quittant le champ. Montrer l'état en toutes lettres, au même endroit : « Enregistrement… », puis « Enregistré ». En cas d'échec, le dire, garder le texte et réessayer.

```html
<div class="fx-note demo-boite">
  <p><b>Réunion client</b><span role="status">Enregistré</span></p>
  <textarea rows="4" aria-label="Note">Valider le budget avec Studio Nova.</textarea>
  <label><input type="checkbox"> Couper le réseau</label>
</div>
```

```css
.fx-note [role=status] { color: #5b616c; font-size: 14px; }
.fx-note [role=status].est-erreur { color: #b3261e; font-weight: 600; }
```

```js
// Un seul enregistrement à la fois : si le texte change pendant l'envoi, un autre suit.
function enregistrerSeul(champ, envoyer, dire, delai = 800) {
  let minuterie, enCours = false, dernier = champ.value;
  async function enregistrer() {
    clearTimeout(minuterie);
    if (enCours || champ.value === dernier) return;
    enCours = true;
    const texte = champ.value;
    dire('Enregistrement…');
    try { await envoyer(texte); dernier = texte; dire('Enregistré'); }
    catch { dire('Pas enregistré, nouvel essai…', true); minuterie = setTimeout(enregistrer, 3000); }
    finally { enCours = false; }
    if (dernier === texte && champ.value !== texte) enregistrer();
  }
  champ.addEventListener('input', () => { clearTimeout(minuterie); minuterie = setTimeout(enregistrer, delai); });
  champ.addEventListener('blur', enregistrer);
  addEventListener('beforeunload', e => { if (champ.value !== dernier) e.preventDefault(); }); // le navigateur demande avant de quitter
}
```

```css demo
.fx-note { display: grid; gap: 10px; width: min(300px, 100%); } .fx-note p { display: flex; justify-content: space-between; align-items: baseline; gap: 8px; margin: 0; }
.fx-note textarea { width: 100%; padding: 10px 12px; border: 1.5px solid #c9ced6; border-radius: 10px; font: inherit; resize: none; }
.fx-note label { display: flex; align-items: center; gap: 8px; min-height: 32px; font-size: 14px; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-note'), statut = el.querySelector('[role=status]'), panne = el.querySelector('[type=checkbox]');
  enregistrerSeul(el.querySelector('textarea'), () => new Promise((ok, ko) => setTimeout(() => (panne.checked ? ko() : ok()), 700)), (t, err = false) => { statut.textContent = t; statut.classList.toggle('est-erreur', err); });
})();
```

**Pièges** : garder un bouton « Envoyer » ou « Publier » pour ce que d'autres verront. Prévoir un retour à la version précédente, car une erreur s'enregistre aussi toute seule. Deux personnes sur la même fiche : comparer les versions côté serveur au lieu d'écraser.
