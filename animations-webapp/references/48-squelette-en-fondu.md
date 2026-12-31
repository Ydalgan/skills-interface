# 48. Squelette en fondu

**Essayer** : relance le chargement.

**Tags** : chargement, carte

**Quand** : grille de cartes, liste, tableau de bord. La version calme de ANIM-05, à prendre quand plusieurs blocs se chargent en même temps.

**À dire à Claude** : « skeleton transition, même taille que le contenu, en fondu ».

**Mouvement mesuré** : le gris s'efface pendant que le contenu apparaît, au même endroit et à la même taille : rien ne bouge. Sans cela, le squelette disparaît d'un coup, comme un flash.

```html
<div class="fx-cartes" aria-busy="true">
  <article><div><i style="background:#2f6fed">S</i><b>Site web</b><small>12 tâches, vendredi</small><progress max="100" value="72" aria-label="Avancement"></progress></div></article>
  <article><div><i style="background:#8b3ff0">A</i><b>Application</b><small>8 tâches, lundi</small><progress max="100" value="45" aria-label="Avancement"></progress></div></article>
</div>
```

```css
.fx-cartes article { display: grid; }
.fx-cartes article > * { grid-area: 1 / 1; transition: opacity .24s ease-out; }
.fx-cartes article > div:first-child { opacity: 0; }
.fx-cartes__os { display: grid; align-content: start; gap: 10px; animation: fx-os 1.4s ease-in-out infinite alternate; }
.fx-cartes__os span { height: 13px; border-radius: 5px; background: #454955; }
.fx-cartes__os span:first-child { width: 36px; height: 36px; border-radius: 50%; } .fx-cartes__os span:nth-child(3) { width: 62%; }
.fx-cartes article.est-prete > div:first-child { opacity: 1; } .fx-cartes article.est-prete > .fx-cartes__os { opacity: 0; animation: none; }
@keyframes fx-os { to { opacity: .55; } }
@media (prefers-reduced-motion: reduce) { .fx-cartes article > * { transition: none; animation: none; } }
```

```js
// La place est tenue par le contenu lui-même : aucune taille à recopier.
function initCartes(root = document) {
  root.querySelectorAll('.fx-cartes article').forEach(a => {
    const os = Object.assign(document.createElement('div'), { className: 'fx-cartes__os', innerHTML: '<span></span><span></span><span></span>' });
    os.setAttribute('aria-hidden', 'true'); a.append(os); a.firstElementChild.inert = true;
  });
}
// À appeler carte par carte, dès que ses données sont écrites.
function cartePrete(article) {
  article.classList.add('est-prete'); article.firstElementChild.inert = false;
  const grille = article.parentElement;
  if (!grille.querySelector('article:not(.est-prete)')) grille.removeAttribute('aria-busy');
}
```

```css demo
.fx-cartes { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; width: min(330px, 100%); padding: 12px; border-radius: 18px; background: #15161a; color: #fff; } .fx-cartes article { padding: 14px; border-radius: 12px; background: #2a2d35; } .fx-cartes article > div:first-child { display: grid; justify-items: start; }
.fx-cartes article i { display: grid; place-items: center; width: 36px; height: 36px; margin-bottom: 10px; border-radius: 50%; font-style: normal; font-weight: 700; } .fx-cartes small { min-height: 2.6em; color: #b4b9c4; font-size: 13px; line-height: 1.3; } .fx-cartes progress { width: 100%; height: 5px; margin-top: 12px; accent-color: #fff; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-cartes'), cartes = el.querySelectorAll('article');
  const jouer = () => { el.setAttribute('aria-busy', 'true'); cartes.forEach((c, i) => { c.classList.remove('est-prete'); setTimeout(() => cartePrete(c), 1500 + i * 350); }); };
  const encore = Object.assign(document.createElement('button'), { textContent: 'Rejouer', className: 'replay' });
  encore.onclick = jouer; el.after(encore); jouer();
})();
```

**Pièges** : sous 200 ms d'attente, ne rien montrer du tout. Dans une vraie application, réserver la place avec la hauteur habituelle du contenu, qui n'est pas encore connu. En cas d'échec, remplacer par un message et « Réessayer ».
