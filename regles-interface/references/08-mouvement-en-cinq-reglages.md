# 08. Mouvement en cinq réglages

**Essayer** : ouvre et ferme, puis compare les deux colonnes.

**Tags** : menu

**Quand** : panneau, menu, fenêtre ou message qui apparaît et disparaît. Deux applications identiques semblent bâclée ou soignée selon ces seuls réglages.

**Règle** : 1. jamais linéaire, une courbe qui démarre vite et freine ; 2. entre 200 et 300 ms, pas plus ; 3. l'élément part du bouton touché, pas du centre ; 4. il sort plus vite qu'il n'est entré ; 5. il repart par le même chemin.

**Fluidité** : viser 60 images par seconde, et jamais moins de 24, où le mouvement saccade. N'animer que `transform`, `translate`, `scale` et `opacity`.

```html
<div class="demo-duo demo-mouvement">
  <div><b>Bâclé</b><div class="demo-lent" data-panneau>Petite<br>Moyenne<br>Grande</div><button class="fx-focus" type="button" aria-expanded="false">Tailles</button></div>
  <div><b>Soigné</b><div class="fx-panneau" data-panneau>Petite<br>Moyenne<br>Grande</div><button class="fx-focus" type="button" aria-expanded="false">Tailles</button></div>
</div>
```

```css
:root { --entree: 250ms cubic-bezier(.22, 1, .36, 1); --sortie: 160ms ease-in; }
.fx-panneau { transform-origin: 50% calc(100% + 30px); scale: .7; opacity: 0; visibility: hidden; transition: scale var(--sortie), opacity var(--sortie), visibility 0s 160ms; }
.fx-panneau.est-ouvert { scale: 1; opacity: 1; visibility: visible; transition: scale var(--entree), opacity 120ms, visibility 0s; }
@media (prefers-reduced-motion: reduce) { .fx-panneau, .fx-panneau.est-ouvert { scale: 1; transition: none; } }
```

```js
function basculerPanneau(panneau, bouton, ouvert) {
  panneau.classList.toggle('est-ouvert', ouvert);
  bouton.setAttribute('aria-expanded', ouvert);
}
```

```css demo
.demo-mouvement > div { grid-template-rows: auto 1fr auto; }
.demo-mouvement [data-panneau] { align-self: end; padding: 10px 12px; border-radius: 12px; background: #e4e8ef; line-height: 1.7; }
.demo-mouvement button { min-height: 44px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
.demo-lent { scale: 0; opacity: 0; transition: scale .9s linear, opacity .9s linear; }
.demo-lent.est-ouvert { scale: 1; opacity: 1; }
```

```js demo
(() => {
  let ouvert = false;
  document.querySelectorAll('.demo-mouvement button').forEach(b => b.addEventListener('click', () => {
    ouvert = !ouvert;
    document.querySelectorAll('.demo-mouvement > div').forEach(d => basculerPanneau(d.querySelector('[data-panneau]'), d.querySelector('button'), ouvert));
  }));
})();
```

**Pièges** : le linéaire reste juste pour ce qui mesure du temps ou tourne sans fin : barre d'avancement, appui maintenu, roue. Avant de régler un mouvement, vérifier avec REGLE-04 qu'il est utile.
