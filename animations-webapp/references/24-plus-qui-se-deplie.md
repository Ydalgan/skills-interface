# 24. Plus qui se déplie

**Essayer** : clique sur le bouton rond, puis choisis une action.

**Tags** : bouton, menu

**Quand** : une page où l'on crée plusieurs sortes de choses, surtout sur téléphone : note, photo, rendez-vous. De deux à quatre actions. Pour des actions secondaires attachées à un élément, ANIM-07 convient mieux.

**Mouvement mesuré** : la page s'assombrit, le plus tourne en croix, et les actions sortent du bouton l'une après l'autre, à 0,06 s d'écart, avec un petit dépassement.

```html
<div class="fx-dial">
  <ul inert><li><button type="button">Écrire une note</button></li><li><button type="button">Note vocale</button></li><li><button type="button">Photo</button></li></ul>
  <button class="fx-dial__plus fx-focus" type="button" aria-expanded="false" aria-label="Ajouter"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></button>
</div>
```

```css
.fx-dial { position: relative; width: min(290px, 100%); height: 240px; overflow: hidden; border-radius: 20px; background: #f4f3ef; color: #16181d; }
.fx-dial::before { content: ""; position: absolute; inset: 0; background: #0000; transition: background .2s; pointer-events: none; }
.fx-dial.is-open::before { background: #0007; pointer-events: auto; }
.fx-dial ul { position: absolute; right: 16px; bottom: 84px; display: grid; justify-items: end; gap: 10px; margin: 0; padding: 0; list-style: none; }
.fx-dial li { --n: 0; transform-origin: 90% 100%; opacity: 0; translate: 0 calc(60px + (2 - var(--n)) * 46px); scale: .5; transition: opacity .1s, translate .15s, scale .15s; }
.fx-dial li:nth-last-child(2) { --n: 1; } .fx-dial li:nth-last-child(3) { --n: 2; }
.fx-dial li button { min-height: 40px; padding: 0 18px; border: 0; border-radius: 20px; background: #fff; color: inherit; font: inherit; font-size: 15px; font-weight: 600; cursor: pointer; box-shadow: 0 4px 14px #0003; }
.fx-dial.is-open li { opacity: 1; translate: 0; scale: 1; transition: opacity .12s, translate .4s var(--fx-spring-soft), scale .4s var(--fx-spring-soft); transition-delay: calc(var(--n) * 60ms); }
.fx-dial li button:focus-visible { outline: 3px solid var(--fx-focus); outline-offset: 2px; }
.fx-dial__plus { position: absolute; right: 16px; bottom: 16px; display: grid; place-items: center; width: 56px; height: 56px; padding: 0; border: 0; border-radius: 50%; background: #1f2d52; color: #fff; cursor: pointer; transition: background .2s; }
.fx-dial__plus svg { width: 26px; fill: none; stroke: currentColor; stroke-width: 2.5; stroke-linecap: round; transition: rotate .3s var(--fx-spring); }
.fx-dial.is-open .fx-dial__plus { background: #16181d; }
.fx-dial.is-open .fx-dial__plus svg { rotate: 45deg; }
@media (prefers-reduced-motion: reduce) { .fx-dial *, .fx-dial::before { transition: none !important; } }
```

```js
function initDial(root = document) {
  root.querySelectorAll('.fx-dial').forEach(el => {
    const plus = el.querySelector('.fx-dial__plus'), liste = el.querySelector('ul');
    const basculer = (ouvrir, rendre) => {
      el.classList.toggle('is-open', ouvrir);
      plus.setAttribute('aria-expanded', ouvrir);
      liste.inert = !ouvrir;
      if (rendre) plus.focus({ preventScroll: true });
    };
    plus.addEventListener('click', () => basculer(!el.classList.contains('is-open')));
    liste.addEventListener('click', e => { if (e.target.closest('button')) basculer(false, true); });
    el.addEventListener('keydown', e => { if (e.key === 'Escape' && el.classList.contains('is-open')) basculer(false, true); });
    document.addEventListener('pointerdown', e => { if (el.classList.contains('is-open') && !e.target.closest('.fx-dial__plus, .fx-dial li')) basculer(false); });
  });
}
```

**Pièges** : dans l'ordre du clavier, la liste vient avant le bouton : après l'ouverture, on y accède avec Maj+Tab. Si le clavier est très utilisé, placer la liste après le bouton. Sur iPhone, ajouter `env(safe-area-inset-bottom)` à la position.
