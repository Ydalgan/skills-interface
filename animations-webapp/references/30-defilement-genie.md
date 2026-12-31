# 30. Défilement génie

**Essayer** : fais défiler vite, puis lentement.

**Tags** : défilement, liste, image

**Quand** : liste de réalisations, portfolio, galerie de grandes cartes. Pas sur une liste de travail.

**Mouvement mesuré** : pendant le défilement, les côtés des cartes se courbent comme une feuille aspirée, plus larges à un bout de l'écran qu'à l'autre. À l'arrêt, ils redeviennent droits. Ici les bords sont découpés en courbe ; déformer aussi l'image demanderait WebGL.

```html
<div class="fx-view" tabindex="0" role="region" aria-label="Réalisations">
  <div class="fx-bend"><article><b>1</b><h3>Îles Canaries</h3></article><article><b>2</b><h3>Atelier Nord</h3></article><article><b>3</b><h3>Collectif Héros</h3></article><article><b>4</b><h3>Glace Boba</h3></article><article><b>5</b><h3>Forner</h3></article></div>
</div>
```

```css
.fx-bend { display: grid; gap: 6px; padding: 6px 12%; background: #0c0c0d; }
.fx-bend article { display: flex; justify-content: space-between; flex-direction: column; height: 190px; padding: 18px 44px; background: #e9e8e4 linear-gradient(135deg, #5b5f66, #23262b) no-repeat 44px 18px / 90px 90px; color: #16181d; }
.fx-bend b { align-self: flex-end; }
.fx-bend h3 { margin: 0; font-size: 28px; line-height: 1; }
```

```js
function initBend(root = document) {
  if (fxReduced()) return;
  root.querySelectorAll('.fx-bend').forEach(el => {
    const cartes = [...el.children];
    let sc = el.parentElement;
    while (sc && !/auto|scroll/.test(getComputedStyle(sc).overflowY)) sc = sc.parentElement;
    const lire = () => (sc ? { y: sc.scrollTop, h: sc.clientHeight, haut: sc.getBoundingClientRect().top } : { y: scrollY, h: innerHeight, haut: 0 });
    let avant = lire().y, force = 0, droit = true;
    fxLoop(el, dt => {
      if (!dt) return;
      const { y, h, haut } = lire(), v = fxClamp((y - avant) / dt / 1200, -1, 1); avant = y;
      force += (v - force) * (1 - Math.exp(-dt * (Math.abs(v) > Math.abs(force) ? 14 : 5)));
      if (Math.abs(force) < .004) { if (!droit) cartes.forEach(c => { c.style.clipPath = ''; }); droit = true; return; }
      droit = false;
      for (const c of cartes) {
        const r = c.getBoundingClientRect();
        if (r.bottom < haut || r.top > haut + h) continue;
        const g = [], d = [];
        for (let i = 0; i <= 8; i++) {
          const pos = fxClamp((r.top + r.height * i / 8 - haut) / h), bout = force > 0 ? 1 - pos : pos;
          const creux = bout * bout * Math.abs(force) * 17;
          g.push(`${creux}% ${i * 12.5}%`); d.unshift(`${100 - creux}% ${i * 12.5}%`);
        }
        c.style.clipPath = `polygon(${[...g, ...d].join()})`;
      }
    });
  });
}
```

**Pièges** : laisser une marge intérieure d'au moins 17 % de chaque côté, sinon la courbe mange le texte. Ne pas remplacer le défilement du navigateur par un défilement « lissé » : on perd le clavier et l'inertie du téléphone.
