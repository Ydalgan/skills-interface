# 34. Police sans saut

**Essayer** : relance, et regarde le bouton de chaque côté quand la police arrive.

**Tags** : performance, texte

**Quand** : tout site qui utilise sa propre police. Le texte s'affiche d'abord avec une police de secours ; si elle est plus large ou plus étroite, tout bouge au remplacement.

**À dire à Claude** : « précharge les polices, avec une police de secours de la même taille ».

**Règle** : précharger la police principale depuis son propre serveur, et régler la police de secours pour qu'elle prenne exactement la même largeur (`size-adjust`). Le texte reste lisible tout de suite, et reste à sa place.

```html
<div class="demo-duo fx-police"><div><b>Sans réglage</b><p data-secours="brut">La boutique ouvre vendredi matin</p><button type="button">Venir</button></div><div><b>Réglée</b><p data-secours="regle">La boutique ouvre vendredi matin</p><button type="button">Venir</button></div></div>
```

```css
body { font-family: "Ma Police", "Ma Police secours", sans-serif; }
```

```js
// De combien agrandir la police de secours pour qu'elle occupe la même largeur. À lancer une fois, police chargée.
function ajustementSecours(police, secours, texte = 'Portez ce vieux whisky au juge blond qui fume, 0123456789') {
  const c = document.createElement('canvas').getContext('2d'), large = f => { c.font = `100px ${f}`; return c.measureText(texte).width; };
  return Math.round(large(police) / large(secours) * 1000) / 10;
}
// Ce qu'il faut écrire : la balise dans <head>, puis les deux @font-face.
const reglagePolice = ({ nom, fichier, secours = 'Arial', ajustement }) => `<link rel="preload" href="${fichier}" as="font" type="font/woff2" crossorigin>
@font-face { font-family: "${nom}"; src: url("${fichier}") format("woff2"); font-display: swap; }
@font-face { font-family: "${nom} secours"; src: local("${secours}"); size-adjust: ${ajustement}%; }`;
```

```css demo
.fx-police { width: min(304px, 100%); } .fx-police p { margin: 8px 0; font-size: 18px; line-height: 1.24; } .fx-police > div { display: block; height: 212px; } .fx-police button { width: 100%; min-height: 40px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-weight: 600; } .demo-recharge { min-height: 44px; padding: 0 18px; border: 0; border-radius: 10px; background: #fff; color: #16181d; font: inherit; font-weight: 600; cursor: pointer; }
```

```js demo
(() => {
  const finale = '"Arial Narrow", "Roboto Condensed", Impact, sans-serif', secours = 'Verdana, "DejaVu Sans", sans-serif', textes = document.querySelectorAll('.fx-police p');
  document.head.append(Object.assign(document.createElement('style'), { textContent: `@font-face { font-family: "Secours reglee"; src: local("Verdana"), local("DejaVu Sans"); size-adjust: ${ajustementSecours(finale, secours)}%; }` }));
  const jouer = () => { textes.forEach(p => { p.style.fontFamily = p.dataset.secours === 'regle' ? `"Secours reglee", ${secours}` : secours; }); setTimeout(() => textes.forEach(p => { p.style.fontFamily = finale; }), 1600); };
  const b = Object.assign(document.createElement('button'), { className: 'demo-recharge', textContent: 'Recharger la page' }); b.onclick = jouer; document.querySelector('.fx-police').after(b); jouer();
})();
```

**Pièges** : précharger une ou deux polices au plus, sinon elles retardent le reste. Ne garder que les graisses utilisées. Un réglage par graisse si le gras et le normal n'ont pas la même largeur. Les polices déjà présentes sur l'appareil (`system-ui`) évitent tout ce travail.
