# 11. Grouper les longs numéros

**Essayer** : tape ou colle un numéro, même avec des points ou des tirets.

**Tags** : formulaire, texte

**Quand** : téléphone, IBAN, numéro de carte, de série ou de dossier, code reçu par message. C'est le « chunking » : quatre petits groupes se relisent et se dictent mieux que seize chiffres.

**Règle** : grouper à l'affichage et pendant la saisie, comme sur le document d'origine : par deux pour un téléphone, par quatre pour un IBAN ou une carte. Accepter tout ce que l'on colle, et enregistrer sans les espaces.

```html
<div class="fx-numeros demo-boite">
  <label>Téléphone<input type="tel" data-groupes="2" data-max="10" inputmode="numeric" autocomplete="off" value="0612345678"></label>
  <label>Numéro de série<input type="text" data-groupes="4" data-max="16" data-lettres autocapitalize="characters" autocomplete="off" spellcheck="false" value="KX71203345AB9082"></label>
  <p>Enregistré : <output></output></p>
</div>
```

```css
.fx-numeros input { width: 100%; min-height: 44px; padding: 0 12px; border: 1.5px solid #c9ced6; border-radius: 10px; font: inherit; font-size: 16px; font-weight: 400; font-variant-numeric: tabular-nums; }
```

```js
const grouper = (brut, taille) => brut.match(new RegExp(`.{1,${taille}}`, 'g'))?.join(' ') ?? '';
function initNumeros(root = document) {
  root.querySelectorAll('[data-groupes]').forEach(champ => {
    const nettoyer = t => t.toUpperCase().replace('lettres' in champ.dataset ? /[^A-Z0-9]/g : /\D/g, '');
    const poser = () => {
      const avant = nettoyer(champ.value.slice(0, champ.selectionStart ?? champ.value.length)).length; // le curseur reste derrière le même chiffre
      const brut = nettoyer(champ.value).slice(0, champ.dataset.max), texte = grouper(brut, champ.dataset.groupes);
      champ.dataset.valeur = brut; // la valeur à envoyer
      if (texte === champ.value) return;
      champ.value = texte;
      if (document.activeElement === champ) { const rang = grouper(brut.slice(0, avant), champ.dataset.groupes).length; champ.setSelectionRange(rang, rang); }
    };
    champ.addEventListener('input', poser); poser();
  });
}
```

```css demo
.fx-numeros { display: grid; gap: 12px; width: min(300px, 100%); } .fx-numeros label { display: grid; gap: 5px; font-weight: 600; }
.fx-numeros p { margin: 0; min-height: 2.8em; font-size: 14px; overflow-wrap: anywhere; }
```

```js demo
(() => {
  const boite = document.querySelector('.fx-numeros'), sortie = boite.querySelector('output');
  boite.addEventListener('input', e => { sortie.textContent = e.target.dataset.valeur || 'rien'; });
  setTimeout(() => { sortie.textContent = boite.querySelector('input').dataset.valeur; });
})();
```

**Pièges** : la mise en forme à la française suppose un numéro français : pour l'étranger, garder ce que l'utilisateur tape. Pour une vraie carte bancaire, utiliser le champ du service de paiement. Un seul champ : six petites cases cassent le collage et les lecteurs d'écran.
