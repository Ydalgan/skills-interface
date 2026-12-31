# 03. Coins concentriques

**Essayer** : fais varier la marge et compare les deux cartes.

**Tags** : mise en page, carte

**Quand** : un élément arrondi en contient un autre près de son bord : bouton dans une carte, image dans une vignette, onglet dans sa barre.

**Règle** : rayon intérieur = rayon extérieur − bordure − marge. Les deux arcs partagent alors le même centre et l'écart reste constant dans l'angle. Une bordure d'un seul pixel compte.

**Exception** : avec une grande marge, la soustraction tombe à zéro et donne un coin sec. Ne jamais descendre sous la moitié du rayon extérieur, puis revenir peu à peu au rayon habituel de l'élément, atteint quand l'écart vaut deux fois le rayon extérieur.

```html
<div class="fx-coins">
  <div class="fx-coins__cartes"><figure><div class="fx-carte is-pareil"><button type="button" tabindex="-1">Ouvrir</button></div><figcaption>Même rayon</figcaption></figure><figure><div class="fx-carte"><button type="button" tabindex="-1">Ouvrir</button></div><figcaption>Concentrique</figcaption></figure></div>
  <label>Marge <input type="range" min="2" max="52" value="8" data-var="--marge"><output></output></label>
  <label>Rayon <input type="range" min="8" max="32" value="24" data-var="--rayon"><output></output></label>
</div>
```

```css
.fx-carte {
  --rayon: 24px; --marge: 8px; --bord: 1px;
  --propre: 24px;                                      /* rayon habituel du bouton, seul dans la page */
  --ecart: calc(var(--marge) + var(--bord));
  padding: var(--marge); border: var(--bord) solid #0003; border-radius: var(--rayon);
}
.fx-carte > * {
  border-radius: max(
    var(--rayon) - var(--ecart),                       /* concentrique */
    clamp(var(--rayon) / 2, var(--rayon) / 2 + (var(--ecart) - var(--rayon) * 1.25) * .667, max(var(--propre), var(--rayon) / 2))
  );
}
```

```css demo
.fx-coins { display: grid; gap: 8px; width: min(380px, 100%); font-size: 14px; }
.fx-coins__cartes { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.fx-coins figure { margin: 0; text-align: center; }
.fx-coins figcaption { margin-top: 6px; }
.fx-coins .fx-carte { display: grid; height: 134px; background: #2a2d36; color: #fff; }
.fx-coins .fx-carte > * { min-width: 0; min-height: 0; padding: 0; border: 0; background: #f1f1ee; color: #16181d; font: inherit; font-weight: 600; overflow: hidden; }
.fx-coins .is-pareil > * { border-radius: var(--rayon); }
.fx-coins label { display: grid; grid-template-columns: 52px 1fr 44px; align-items: center; gap: 8px; }
.fx-coins input { min-width: 0; accent-color: #fff; }
```

```js
// Même calcul en JavaScript, pour une valeur fixe à écrire dans un fichier de style.
function rayonInterieur(rayon, marge, bord = 0, propre = rayon) {
  const ecart = marge + bord, moitie = rayon / 2;
  const retour = moitie + (propre - moitie) * Math.min(1, Math.max(0, (ecart - rayon * 1.25) / (rayon * .75)));
  return Math.max(rayon - ecart, moitie, retour);
}
function initCoins(root = document) {
  root.querySelectorAll('.fx-coins').forEach(el => el.querySelectorAll('input').forEach(i => {
    const poser = () => { el.querySelectorAll('.fx-carte').forEach(c => { c.style.setProperty(i.dataset.var, i.value + 'px'); if (i.dataset.var === '--rayon') c.style.setProperty('--propre', i.value + 'px'); }); i.nextElementSibling.textContent = i.value + ' px'; };
    i.addEventListener('input', poser); poser();
  }));
}
```

**Pièges** : la pente .667 du CSS suppose que l'élément a le même rayon que sa carte ; sinon utiliser `rayonInterieur()`. Le début du retour, à 1,25 fois le rayon, est lu sur le graphique de la vidéo, donc approximatif. Une ombre dessinée par `box-shadow` à la place de la bordure s'ajoute à l'extérieur : ne pas la soustraire.
