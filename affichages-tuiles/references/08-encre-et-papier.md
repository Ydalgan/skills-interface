# 08. Encre et papier

**Essayer** : touche l'heure pour inverser le noir et le blanc.

**Tags** : tableau de bord, texte

**Quand** : beaucoup de texte et de chiffres, document à imprimer, écran à encre électronique, outil où rien ne doit distraire.

**Reconnaître** : ni fond de tuile, ni arrondi, ni couleur. Un trait noir épais ouvre chaque bloc, des filets fins séparent les lignes, et la hiérarchie vient seulement de la taille et de la graisse du texte.

**Origine** : ajout de la bibliothèque, il ne vient pas du panneau mural.

```html
<div class="tb tb-encre">
  <button class="tu" type="button" aria-label="10:42, inverser les couleurs"><span class="tu-grand">10:42</span><span class="tu-texte tu-coupe">Sam. 26 décembre</span></button>
  <section class="tu"><p class="tu-texte">Paris</p><b class="tu-moyen">6°</b><p class="tu-doux tu-coupe">Éclaircies</p></section>
  <section class="tu tb-encre__horaires"><p><time>12:30</time>Déjeuner</p><p><time>17:00</time>Cinéma</p><p><time>20:00</time>Garde</p></section>
  <section class="tu tb-encre__horaires"><p>Lever<b>08:43</b></p><p>Coucher<b>16:58</b></p><p>Pluie<b>20 %</b></p></section>
</div>
```

```css
.tb-encre { --page: #fff; --encre: #111; --doux: #4a4a4a; --trait: #111; --tuile: none; --rayon: 0; --ecart: 16px; --marge: 8px 0 0; }
.tb-encre.est-inverse { --page: #000; --encre: #fff; --doux: #c4c4c4; --trait: #fff; }
.tb-encre .tu { align-content: start; gap: 6px; padding: var(--marge); border-top: 4px solid var(--trait); }
.tb-encre .tb-encre__horaires { gap: 0; }
.tb-encre__horaires p { display: flex; justify-content: space-between; gap: 10px; padding: 5px 0; font-size: clamp(14px, 13cqh, 24px); border-bottom: 1px solid var(--trait); }
.tb-encre__horaires p:last-child { border: 0; }
.tb-encre__horaires time, .tb-encre__horaires b { font-weight: 800; font-variant-numeric: tabular-nums; }
```

```js
function initEncre(root = document) {
  root.querySelectorAll('.tb-encre').forEach(p => p.querySelector('button')?.addEventListener('click', () => p.classList.toggle('est-inverse')));
}
```

**Pièges** : sans couleur, une alerte doit se distinguer autrement : bloc inversé, ou mot écrit en toutes lettres. Sur un écran à encre, retirer les animations et rafraîchir une fois par minute au plus. Ne pas adoucir le noir en gris clair pour « faire élégant » : la lisibilité est tout l'intérêt de ce style.
