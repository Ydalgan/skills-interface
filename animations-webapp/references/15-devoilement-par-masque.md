# 15. Dévoilement par masque

**Essayer** : clique sur « Rejouer ».

**Tags** : image, texte

**Quand** : faire entrer une image, un titre ou un bloc important à l'arrivée dans l'écran. Un seul bloc par écran, pas toute la page.

**Mouvement mesuré** : l'image se découvre du bas vers le haut en 0,4 s environ, à pleine opacité, avec ses coins déjà arrondis. Le texte arrive juste après.

```html
<figure class="fx-unmask">
  <svg viewBox="0 0 280 150" role="img" aria-label="Montagnes au coucher du soleil"><rect width="280" height="150" fill="#ffb877"/><circle cx="205" cy="45" r="20" fill="#fff3d0"/><path d="M0 150 90 60l90 90z" fill="#a9623a"/><path d="M120 150l90-70 90 70z" fill="#6d3420"/></svg>
  <figcaption><span>Nouveautés de l'été</span></figcaption>
</figure>
```

```css
.fx-unmask { width: min(280px, 100%); margin: 0; }
.fx-unmask > :first-child { display: block; width: 100%; clip-path: inset(100% 0 0 0 round 14px); }
.fx-unmask figcaption { margin-top: 10px; overflow: hidden; font-weight: 700; }
.fx-unmask figcaption span { display: block; translate: 0 110%; }
.fx-unmask.is-in > :first-child { clip-path: inset(0 0 0 0 round 14px); transition: clip-path .55s var(--fx-out); }
.fx-unmask.is-in figcaption span { translate: 0; transition: translate .45s .18s var(--fx-out); }
@media (prefers-reduced-motion: reduce), (scripting: none) { .fx-unmask > :first-child { clip-path: none !important; } .fx-unmask figcaption span { translate: 0 !important; } }
```

```js
function initUnmask(root = document) {
  const vue = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); vue.unobserve(e.target); } }), { threshold: .3 });
  root.querySelectorAll('.fx-unmask').forEach(el => vue.observe(el));
}
```

```js demo
(() => {
  const el = document.querySelector('.fx-unmask'), b = Object.assign(document.createElement('button'), { className: 'replay', type: 'button', textContent: 'Rejouer' });
  el.after(b);
  b.onclick = () => { el.classList.remove('is-in'); setTimeout(() => el.classList.add('is-in'), 250); };
})();
```

**Pièges** : observer le conteneur, jamais l'élément masqué, car un élément entièrement découpé peut ne pas être vu par l'observateur. Ne pas l'appliquer à l'image principale du haut de page : elle semblerait plus lente à charger.
