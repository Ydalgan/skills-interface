# 34. Carrousel cylindre

**Essayer** : fais glisser les cartes et lâche avec de l'élan.

**Tags** : 3D, carte

**Quand** : montrer des réalisations, des biens ou des logos de façon continue. De huit à quatorze cartes. Si chaque carte doit être lue, une grille est plus utile.

**Mouvement mesuré** : les cartes tapissent l'intérieur d'un cylindre un peu incliné, celles des côtés paraissent plus proches. On le fait tourner à la main et il continue sur son élan. Dans la vidéo chaque carte est aussi bombée ; ici elles restent plates.

```html
<div class="fx-cyl fx-focus" tabindex="0" role="group" aria-label="Réalisations, flèches gauche et droite pour tourner">
  <div class="fx-cyl__roue"><a href="#a">Fantôme</a><a href="#b">Graphite</a><a href="#c">Paramètre</a><a href="#d">Balise</a><a href="#e">Vagabond</a><a href="#f">Merlin</a><a href="#g">Citron</a><a href="#h">Atelier</a><a href="#i">Boréal</a><a href="#j">Sillage</a></div>
</div>
```

```css
.fx-cyl { width: min(360px, 100%); height: 220px; overflow: hidden; border-radius: 18px; background: #fbfbf9; perspective: 420px; cursor: grab; touch-action: pan-y; user-select: none; -webkit-user-select: none; }
.fx-cyl:active { cursor: grabbing; }
.fx-cyl__roue { position: absolute; left: 50%; top: 50%; transform-style: preserve-3d; transform: translateZ(140px) rotateX(-7deg) rotateY(var(--a, 0deg)); }
.fx-cyl a { position: absolute; width: 150px; height: 96px; margin: -48px 0 0 -75px; display: grid; place-items: center; border-radius: 10px; background: hsl(calc(var(--i) * 47) 62% 40%); color: #fff; font-weight: 700; text-decoration: none; backface-visibility: hidden; transform: rotateY(calc(var(--i) * var(--pas))) translateZ(calc(var(--r) * -1)); }
```

```js
function initCyl(root = document) {
  root.querySelectorAll('.fx-cyl').forEach(el => {
    const roue = el.querySelector('.fx-cyl__roue'), cartes = [...roue.children], pas = 360 / cartes.length;
    const rayon = (cartes[0].offsetWidth + 14) / 2 / Math.tan(Math.PI / cartes.length);
    roue.style.setProperty('--pas', pas + 'deg'); roue.style.setProperty('--r', rayon + 'px');
    cartes.forEach((c, i) => { c.style.setProperty('--i', i); c.draggable = false; });
    let angle = 0, v = fxReduced() ? 0 : 7, main = null, parcours = 0, cible = null;
    const degres = px => px / rayon * 57.3 * .7;
    el.addEventListener('pointerdown', e => { if (e.button) return; main = { x: e.clientX, t: e.timeStamp }; parcours = 0; v = 0; cible = null; });
    el.addEventListener('pointermove', e => {
      if (!main) return;
      const d = degres(e.clientX - main.x), dt = Math.max(e.timeStamp - main.t, 1) / 1000;
      parcours += Math.abs(e.clientX - main.x);
      if (parcours > 6 && !el.hasPointerCapture(e.pointerId)) el.setPointerCapture(e.pointerId);
      angle -= d; v = v * .6 - d / dt * .4; main = { x: e.clientX, t: e.timeStamp };
    });
    ['pointerup', 'pointercancel'].forEach(t => el.addEventListener(t, e => { if (main && e.timeStamp - main.t > 80) v = 0; if (fxReduced()) v = 0; main = null; }));
    el.addEventListener('click', e => { if (parcours > 6) e.preventDefault(); }, true); // un glissement n'est pas un clic
    const vers = i => { const brut = i * -pas; cible = brut + 360 * Math.round((angle - brut) / 360); v = 0; };
    el.addEventListener('keydown', e => { const s = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (s) { e.preventDefault(); vers(Math.round(-angle / pas) + s); } });
    cartes.forEach((c, i) => c.addEventListener('focus', () => { if (c.matches(':focus-visible')) { vers(i); el.scrollLeft = 0; } }));
    fxLoop(el, dt => {
      if (cible !== null) { angle += (cible - angle) * (fxReduced() ? 1 : 1 - Math.exp(-dt * 9)); }
      else if (!main) { angle += v * dt; v *= Math.exp(-dt * 1.6); }
      roue.style.setProperty('--a', angle + 'deg');
    });
  });
}
```

```js demo
document.querySelector('.fx-cyl').addEventListener('click', e => e.preventDefault());
```

**Pièges** : sans seuil de glissement, chaque lancer ouvrirait un lien. Ne pas le faire tourner sans fin tout seul : le texte devient illisible et il faudrait un bouton pause. Fixer la largeur des cartes avant l'initialisation, le rayon en dépend.
