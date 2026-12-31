# 73. Orange pelée

**Essayer** : touche « Rejouer » et regarde l'épluchure tomber.

**Tags** : chargement, graphique, ludique

**Quand** : installation, mise à jour, préparation d'un document : avancement connu, une seule chose à la fois.

**À dire à Claude** : « orange peel », le cercle de progression est une orange qu'on épluche.

**Mouvement mesuré** : la peau se retire de haut en bas selon l'avancement, l'épluchure pend à droite et tombe à la fin.

```html
<div class="ch-orange" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-label="Installation"><svg viewBox="0 0 200 170" aria-hidden="true"><defs><clipPath id="ch-orange-c"><path class="ch-orange__reste"/></clipPath></defs><circle cx="90" cy="82" r="66" fill="#fff2da"/><circle cx="90" cy="82" r="66" fill="#ff8420" clip-path="url(#ch-orange-c)"/><path class="ch-orange__peau" fill="none" stroke="#f0701a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg><p aria-hidden="true">0 %</p></div>
```

```css
.ch-orange { position: relative; width: 230px; color: #134f41; } .ch-orange svg { display: block; width: 100%; overflow: visible; }
.ch-orange p { position: absolute; left: 0; width: 90%; top: 40%; margin: 0; text-align: center; font-size: 24px; font-weight: 700; font-variant-numeric: tabular-nums; color: #3f2200; }
.ch-orange__peau.is-tombee { translate: 0 90px; rotate: 12deg; opacity: 0; transition: translate .5s ease-in, rotate .5s, opacity .2s .3s; }
```

```js
// Avancement réel : el.dispatchEvent(new CustomEvent('fx:progress', { detail: { value: 0.42 } }))
function initOrange(root = document) {
  root.querySelectorAll('.ch-orange').forEach(el => {
    const reste = el.querySelector('.ch-orange__reste'), peau = el.querySelector('.ch-orange__peau'), texte = el.querySelector('p');
    let vu = 0, cible = 0, raf = 0;
    const dessiner = () => {
      const y = 14 + vu * 138, demi = Math.sqrt(Math.max(0, 66 ** 2 - (y - 82) ** 2)), x = 90 + demi;
      reste.setAttribute('d', `M0 ${y - 5}Q90 ${y + 10} 200 ${y + 3}V170H0z`);
      let d = `M${(x - 12).toFixed(1)} ${(y + 3).toFixed(1)}`, n = Math.round(vu * 7); // l'épluchure pend en zigzag
      if (vu > .03) { d += `l${18 + vu * 6} 1`; for (let i = 0; i < n; i++) d += i % 2 ? 'q9 5 0 8l-4 1' : 'q-14 1 -13 8l12 1'; }
      peau.setAttribute('d', vu > .03 ? d : '');
      peau.classList.toggle('is-tombee', vu === 1);
    };
    const suivre = () => { vu += (cible - vu) * (fxReduced() ? 1 : .14); if (Math.abs(cible - vu) < .003) vu = cible; dessiner(); raf = vu === cible ? 0 : requestAnimationFrame(suivre); };
    el.addEventListener('fx:progress', e => {
      cible = fxClamp(e.detail.value);
      el.setAttribute('aria-valuenow', Math.round(cible * 100));
      texte.textContent = cible === 1 ? 'Installé' : Math.round(cible * 100) + ' %';
      if (!raf) raf = requestAnimationFrame(suivre);
    });
    dessiner();
  });
}
```

```html demo
<button class="replay" type="button" style="border-color:#134f41;color:#134f41">Rejouer</button>
```

```css demo
.stage { background: #a3dcc9; gap: 4px; }
```

```js demo
(() => { const el = document.querySelector('.ch-orange'); let id; const jouer = () => { let v = 0; clearInterval(id); const dire = () => el.dispatchEvent(new CustomEvent('fx:progress', { detail: { value: v } })); dire(); id = setInterval(() => { v = Math.min(1, v + .03 + Math.random() * .1); dire(); if (v === 1) clearInterval(id); }, 260); }; document.querySelector('.stage > .replay').addEventListener('click', jouer); jouer(); })();
```

**Pièges** : le pourcentage au centre est un ajout, il dit ce que l'image ne dit pas. Donner l'avancement réel.
