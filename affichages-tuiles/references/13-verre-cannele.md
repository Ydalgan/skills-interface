# 13. Glassmorphism cannelé

**Essayer** : règle la largeur des cannelures.

**Tags** : verre, image, haut de page

**Quand** : fond d'une page d'accueil, pochette, écran de connexion : quand on veut une image présente mais adoucie, sans la flouter.

**Reconnaître** : l'image semble vue à travers une vitre striée. De fines bandes verticales la répètent et la décalent, avec un reflet clair sur un bord et une ombre sur l'autre. Le texte est sur une plaque pleine, jamais sur les bandes.

**À dire à Claude** : « glassmorphism cannelé », ou « verre cannelé » (*fluted glass*). Pas « des lignes en verre » ; la version lisse et floutée est AFFICHAGE-06.

**Origine** : une vidéo sur le nom des styles, qui montre ces « lignes en verre ». Image et code originaux.

```html
<div class="tb tb-cannele">
  <div class="tb-cannele__image" aria-hidden="true"><svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice"><rect width="400" height="300" fill="#a9c1d4"/><g fill="#c3dd3c"><circle cx="90" cy="70" r="58"/><circle cx="300" cy="110" r="78"/><circle cx="150" cy="240" r="84"/><circle cx="372" cy="270" r="50"/></g><g fill="#7da526"><circle cx="112" cy="88" r="26"/><circle cx="330" cy="140" r="36"/><circle cx="184" cy="272" r="38"/></g><g fill="#eff7a8"><circle cx="70" cy="48" r="14"/><circle cx="272" cy="78" r="18"/><circle cx="122" cy="204" r="19"/></g></svg></div>
  <section><p class="tu-texte">Verger ouvert</p><p>Samedi, 10 h à 18 h</p><input type="range" min="10" max="44" value="22" aria-label="Largeur des cannelures"></section>
</div>
```

```css
.tb-cannele { position: relative; display: block; padding: 0; overflow: hidden; }
.tb-cannele__image, .tb-cannele__image > *, .tb-cannele__bande > * { position: absolute; inset: 0; width: 100%; height: 100%; }
.tb-cannele__bande { inset: 0 auto 0 calc(var(--i) * var(--large)) !important; width: calc(var(--large) + .5px) !important; overflow: hidden; }
/* Chaque bande montre une tranche plus large que la sienne, comme une lentille. */
.tb-cannele__bande > svg { width: var(--total); inset: 0 auto 0 calc(var(--i) * var(--large) * -1); transform-origin: calc((var(--i) + .5) * var(--large)) 50%; transform: scaleX(.42); }
.tb-cannele__bande::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, rgb(255 255 255 / .5), rgb(255 255 255 / .06) 24%, transparent 60%, rgb(20 40 60 / .22)); }
.tb-cannele section { position: absolute; inset: auto 14px 14px; max-width: 320px; padding: 14px 16px 6px; border-radius: 16px; background: #fff; color: #16240c; }
.tb-cannele input { width: 100%; height: 40px; margin: 0; accent-color: #4a6a10; }
```

```js
// Découpe l'image en bandes. À relancer si l'image change.
function canneler(cadre, large) {
  const image = cadre.firstElementChild, total = cadre.clientWidth;
  cadre.style.setProperty('--large', large + 'px'); cadre.style.setProperty('--total', total + 'px');
  cadre.querySelectorAll('.tb-cannele__bande').forEach(b => b.remove());
  for (let i = 0; i < Math.ceil(total / large); i++) {
    const bande = Object.assign(document.createElement('div'), { className: 'tb-cannele__bande' });
    bande.style.setProperty('--i', i);
    bande.append(image.cloneNode(true));
    cadre.append(bande);
  }
}
function initCannele(root = document) {
  root.querySelectorAll('.tb-cannele').forEach(p => {
    const cadre = p.querySelector('.tb-cannele__image'), reglage = p.querySelector('input'), poser = () => canneler(cadre, +reglage.value);
    reglage.addEventListener('input', poser);
    new ResizeObserver(poser).observe(cadre);
  });
}
```

**Pièges** : la bande agrandie laisse voir les bords de l'image : la prendre plus large que l'écran. Une cinquantaine de bandes au plus, et l'effet reste fixe : ne pas l'animer sur une tablette. Aucun texte derrière la vitre. Pour une photo, remplacer le dessin par une balise `img` avec `object-fit: cover`.
