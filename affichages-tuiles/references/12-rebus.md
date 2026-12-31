# 12. Rébus

**Essayer** : touche une image dans la phrase.

**Tags** : texte, image, haut de page

**Quand** : titre d'accueil, affiche, page d'événement ou de portfolio, première diapositive. Une phrase courte, dite une fois.

**Reconnaître** : une phrase en capitales très grasses qui remplit la largeur, où de petites images se glissent entre les mots, à la hauteur des lettres.

**À dire à Claude** : « un titre en rébus ». Pas « du texte avec des icônes » : on obtiendrait des pictogrammes à côté du texte.

**Origine** : une vidéo sur le nom des styles. Images et code originaux.

```html
<div class="tb tb-rebus">
  <h2>On part <button type="button" aria-label="à la mer" aria-expanded="false" style="--fond: linear-gradient(#8fd0ea 48%, #1b6f8f 49% 74%, #f0d49a 75%)"></button> dès le matin <button type="button" aria-label="au soleil" aria-expanded="false" style="--fond: radial-gradient(circle at 50% 100%, #fff0b8 0 34%, #ffb02e 35% 58%, #ef6a35 59%)"></button> et on rentre <button type="button" aria-label="sous les étoiles" aria-expanded="false" style="--fond: radial-gradient(circle at 74% 34%, #fff6d8 0 15%, transparent 16%), radial-gradient(circle at 26% 62%, #fff 0 3%, transparent 4%), radial-gradient(circle at 46% 26%, #fff 0 3%, transparent 4%), #28306f"></button> tard</h2>
</div>
```

```css
.tb-rebus { --page: #121212; --encre: #fbf7ec; grid-template: minmax(0, 1fr) / minmax(0, 1fr); align-items: center; padding: 16px; container-type: size; }
.tb-rebus h2 { font: 900 min(13.4cqw, 17cqh)/1.12 Impact, "Roboto Condensed", "Arial Narrow", sans-serif; text-transform: uppercase; letter-spacing: -.005em; text-wrap: balance; }
.tb-rebus h2 button { display: inline-block; width: 1.5em; height: .8em; border-radius: .12em; background: var(--fond) center / cover; vertical-align: -.04em; transition: width .35s cubic-bezier(.22, 1, .36, 1); }
.tb-rebus h2 button[aria-expanded=true] { width: 2.6em; }
@media (prefers-reduced-motion: reduce) { .tb-rebus h2 button { transition: none; } }
```

```js
function initRebus(root = document) {
  root.querySelectorAll('.tb-rebus h2').forEach(titre => titre.addEventListener('click', e => {
    const image = e.target.closest('button');
    if (image) titre.querySelectorAll('button').forEach(b => b.setAttribute('aria-expanded', b === image && b.getAttribute('aria-expanded') !== 'true'));
  }));
}
```

**Pièges** : la phrase doit se comprendre sans les images, et rester lisible à voix haute : chaque image porte le mot qu'elle ajoute. Trois ou quatre images au plus. Mettre de vraies photos dans `--fond` avec `url(…)`. Vérifier le passage à la ligne sur téléphone : une image ne reste pas seule en début de ligne.
