# 69. Papier bulle

**Essayer** : laisse faire, ou éclate les bulles toi-même.

**Tags** : chargement, ludique, tactile

**Quand** : ouverture de fichiers, préparation d'un espace, attente de quelques secondes.

**À dire à Claude** : « bubble wrap », la grille de points devient du papier bulle qui éclate.

**Mouvement mesuré** : les bulles éclatent une à une dans le désordre, toutes les 0,25 s, avec de petits éclats orange ; puis elles se regonflent toutes ensemble.

```html
<div class="ch-bulles" role="group" aria-label="Ouverture des fichiers en cours"><button type="button" aria-label="Bulle"></button></div>
```

```css
.ch-bulles { display: grid; grid-template-columns: repeat(3, 58px); gap: 6px; }
.ch-bulles button { position: relative; width: 58px; height: 58px; padding: 0; border: 0; border-radius: 50%; background: none; cursor: pointer; }
.ch-bulles button::before { content: ""; position: absolute; inset: 0; border-radius: 50%; background: radial-gradient(circle at 100% 100%, #0000 17px, #ff7a45 18px 21px, #0000 22px) 0 0 / 50% 50% no-repeat, #fff5e0; transition: scale .35s var(--fx-spring), opacity .1s; }
.ch-bulles svg { position: absolute; inset: 7px; fill: none; stroke: #fff5e0; stroke-width: 2.5; stroke-linecap: round; opacity: 0; }
.ch-bulles .is-pop::before { scale: .3; opacity: 0; transition: none; } .ch-bulles .is-pop svg { opacity: 1; }
.ch-bulles .is-pop::after { content: ""; position: absolute; inset: 6px; border-radius: 50%; outline: 4px dotted #ff9a5c; animation: ch-eclat .35s ease-out both; }
.ch-bulles button:focus-visible { outline: 3px solid #fff; outline-offset: 1px; }
@keyframes ch-eclat { to { scale: 1.3; opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .ch-bulles button::before { transition: none; } .ch-bulles .is-pop::after { animation: none; opacity: 0; } }
```

```js
function initBulles(root = document) {
  root.querySelectorAll('.ch-bulles').forEach(grille => {
    const modele = grille.firstElementChild;
    modele.innerHTML = '<svg viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="20"/><path d="M22 22l1-9M22 22l9-3M22 22l6 8M22 22l-6 7M22 22l-9-4"/></svg>';
    for (let i = 1; i < 9; i++) grille.append(modele.cloneNode(true));
    const bulles = [...grille.children];
    let attente = 0;
    grille.addEventListener('click', e => { e.target.closest('button')?.classList.add('is-pop'); attente = -.6; }); // la main d'abord, la suite attend
    fxLoop(grille, dt => {
      if (fxReduced()) return;
      attente += dt;
      const pleines = bulles.filter(b => !b.classList.contains('is-pop'));
      if (attente < (pleines.length ? .25 : .8)) return;
      attente = 0;
      if (pleines.length) pleines[Math.random() * pleines.length | 0].classList.add('is-pop');
      else bulles.forEach(b => b.classList.remove('is-pop'));
    });
  });
}
```

```css demo
.stage { background: #0797a6; }
```

**Pièges** : les éclater au doigt est un ajout, la vidéo ne montre que l'éclatement automatique. Annoncer l'attente en texte à côté : une grille de bulles seule n'explique rien.
