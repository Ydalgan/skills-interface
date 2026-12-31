# 26. Révélation liquide

**Essayer** : promène le curseur ou le doigt sur la maison.

**Tags** : image, ludique, haut de page

**Quand** : montrer deux états d'un même sujet sur une page d'accueil : façade et structure, avant et après travaux, produit et intérieur. Une seule fois par site.

**Mouvement mesuré** : le curseur laisse une traînée aux bords fondus, comme un liquide, qui découvre la seconde image. Quand il s'arrête, la tache se referme en une seconde environ.

```html
<div class="fx-lens">
  <svg viewBox="0 0 320 240" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Une maison ; au passage du curseur, sa structure apparaît">
    <defs><filter id="fx-lens-goo" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 22 -9"/></filter>
      <mask id="fx-lens-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="320" height="240"><g class="fx-lens__taches" filter="url(#fx-lens-goo)" fill="#fff"></g></mask></defs>
    <g><rect width="320" height="240" fill="#dff0f7"/><rect y="195" width="320" height="45" fill="#8fbf7f"/><path d="M80 110h160v90H80z" fill="#f4e3c8"/><path d="M62 112 160 42l98 70z" fill="#b5502f"/><path d="M145 145h32v55h-32z" fill="#6b3d24"/><path d="M95 130h34v30H95zM193 130h34v30h-34z" fill="#7fb3cf"/></g>
    <g mask="url(#fx-lens-mask)"><rect width="320" height="240" fill="#12233f"/><g fill="none" stroke="#9fd0ff" stroke-width="1.5"><path d="M80 110h160v90H80zM62 112l98-70 98 70zM80 155h160M107 110v90M134 110v90M188 110v90M215 110v90M111 77v35M160 42v70M209 77v35M111 77h98M0 200h320M145 145h32v55h-32z"/></g></g>
  </svg>
</div>
```

```css
.fx-lens { width: min(340px, 100%); height: 240px; overflow: hidden; border-radius: 18px; touch-action: pan-y; }
.fx-lens svg { display: block; width: 100%; height: 100%; }
```

```js
function initLens(root = document) {
  root.querySelectorAll('.fx-lens').forEach(el => {
    const svg = el.querySelector('svg'), hote = el.querySelector('.fx-lens__taches');
    const taches = Array.from({ length: 14 }, () => ({ x: -99, y: -99, r: 0, n: hote.appendChild(document.createElementNS('http://www.w3.org/2000/svg', 'circle')) }));
    let but = null, energie = 0;
    const viser = e => {
      const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse());
      if (!but || energie < .02) taches.forEach(t => { t.x = p.x; t.y = p.y; });
      but = p; energie = 1;
    };
    el.addEventListener('pointermove', viser);
    el.addEventListener('pointerdown', viser);
    fxLoop(el, dt => {
      if (!but || (energie < .005 && taches[0].r < .1)) return;
      energie *= Math.exp(-dt * 1.8);
      const suivi = 1 - Math.exp(-dt * 28);
      taches.forEach((t, i) => {
        const chef = i ? taches[i - 1] : but;
        t.x += (chef.x - t.x) * suivi; t.y += (chef.y - t.y) * suivi;
        t.r += ((energie > .25 ? 42 * (1 - i / 18) : 0) - t.r) * (1 - Math.exp(-dt * 7));
        t.n.setAttribute('cx', t.x); t.n.setAttribute('cy', t.y); t.n.setAttribute('r', Math.max(0, t.r));
      });
    });
  });
}
```

**Pièges** : les deux images doivent être cadrées exactement pareil. Pour des photos, remplacer les deux groupes par deux `<image>`. L'information cachée doit aussi exister ailleurs : au clavier, l'effet ne se déclenche pas. Les identifiants SVG doivent être uniques si l'effet est présent deux fois.
