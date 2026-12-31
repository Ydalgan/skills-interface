# 17. Modifier sur place

**Essayer** : touche un montant, change-le, puis Entrée. Échap annule.

**Tags** : formulaire, liste

**Quand** : tableau ou fiche où l'on corrige une valeur à la fois : prix, quantité, titre, date. Ouvrir une page « Modifier » pour un seul chiffre fait perdre le fil.

**Règle** : la cellule devient un champ au clic, à la même place et à la même taille. Entrée ou sortie du champ enregistre, Échap rend l'ancienne valeur. Un repère montre au survol que c'est modifiable.

```html
<table class="fx-surplace">
  <thead><tr><th scope="col">Client</th><th scope="col">Montant</th></tr></thead>
  <tbody><tr><th scope="row">Studio Nova</th><td><button type="button" data-valeur="1200" aria-label="Modifier le montant de Studio Nova"></button></td></tr><tr><th scope="row">Atelier Lune</th><td><button type="button" data-valeur="860" aria-label="Modifier le montant d'Atelier Lune"></button></td></tr><tr><th scope="row">Garage Petit</th><td><button type="button" data-valeur="2340" aria-label="Modifier le montant de Garage Petit"></button></td></tr></tbody>
</table>
```

```css
.fx-surplace td { width: 118px; padding: 0; }
.fx-surplace td :is(button, input) { width: 100%; height: 44px; padding: 0 10px; border: 1.5px solid transparent; border-radius: 8px; background: none; color: inherit; font: inherit; font-size: 16px; text-align: right; font-variant-numeric: tabular-nums; }
.fx-surplace td button { cursor: text; }
.fx-surplace td button:is(:hover, :focus-visible) { border-color: #aab0ba; outline: 0; }
.fx-surplace td input { border-color: #1f66c1; background: #fff; outline: 0; }
```

```js
function initSurPlace(root = document, enregistrer = async () => {}) {
  const euros = v => Number(v).toLocaleString('fr', { style: 'currency', currency: 'EUR', maximumFractionDigits: 2, minimumFractionDigits: v % 1 ? 2 : 0 });
  root.querySelectorAll('.fx-surplace [data-valeur]').forEach(bouton => {
    const nom = bouton.getAttribute('aria-label'), afficher = () => { bouton.textContent = euros(bouton.dataset.valeur); bouton.setAttribute('aria-label', `${nom}, ${bouton.textContent}`); };
    afficher();
    bouton.addEventListener('click', () => {
      const champ = Object.assign(document.createElement('input'), { type: 'text', inputMode: 'decimal', value: bouton.dataset.valeur.replace('.', ',') });
      champ.setAttribute('aria-label', nom);
      let fini = false;
      const fermer = async (garder, revenir) => {
        if (fini) return;
        fini = true;
        const avant = bouton.dataset.valeur, texte = champ.value.replace(/[\s€]/g, '').replace(',', '.'), v = Number(texte);
        if (garder && texte && v >= 0) bouton.dataset.valeur = v; // illisible : l'ancienne valeur reste
        afficher(); champ.replaceWith(bouton);
        if (revenir) bouton.focus();
        if (bouton.dataset.valeur !== avant) try { await enregistrer(bouton, v); } catch { bouton.dataset.valeur = avant; afficher(); }
      };
      champ.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); fermer(e.key === 'Enter', true); } });
      champ.addEventListener('blur', () => fermer(true, false));
      bouton.replaceWith(champ); champ.focus(); champ.select();
    });
  });
}
```

```css demo
.fx-surplace { width: min(300px, 100%); padding: 10px; border-radius: 14px; background: #fff; color: #16181d; border-collapse: collapse; border-radius: 14px; overflow: hidden; }
.fx-surplace tr + tr { border-top: 1px solid #e3e6eb; } .fx-surplace th { padding: 6px 12px; text-align: left; font-weight: 500; } .fx-surplace thead th { font-size: 14px; color: #5b616c; } .fx-surplace thead th:last-child { text-align: right; padding-right: 22px; } .fx-surplace td { padding-right: 12px; }
```

**Pièges** : pas pour une valeur qui en change d'autres ou engage de l'argent : là, une page avec un récapitulatif. Dire quand la valeur tapée est refusée, avec ANIM-19. Sur téléphone, la zone à toucher fait au moins 44 px.
