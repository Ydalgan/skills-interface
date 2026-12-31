# 105. Fermeture éclair

**Essayer** : touche « Rejouer ».

**Tags** : graphique, chargement, ludique

**Quand** : compression, regroupement de fichiers, archivage : avancement connu.

**À dire à Claude** : « zip progress », la fermeture éclair se referme sur les photos.

**Mouvement mesuré** : le curseur avance avec le vrai pourcentage, les dents se rejoignent derrière lui. À 100 %, tout est fermé.

```html
<figure class="gr gr-zip" style="--fond: #3b66ff; --encre: #fff" role="progressbar" aria-label="Compression des photos" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><figcaption>Compression<b>0 %</b></figcaption><svg viewBox="0 0 288 170" aria-hidden="true"></svg></figure>
```

```css
.gr-zip { overflow: hidden; } .gr-zip svg { width: calc(100% + 32px); margin-inline: -16px; }
```

```js
// Avancement réel : el.dispatchEvent(new CustomEvent('fx:progress', { detail: { value: 0.42 } }))
function initZip(root = document) {
  const photo = (x, c, r) => `<g transform="translate(${x} 80) rotate(${r})"><rect x="-23" y="-21" width="46" height="42" rx="5" fill="${c}"/><path d="M-17 14L-4-4 5 7l5-5 8 12z" fill="#141a40"/><circle cx="9" cy="-10" r="4" fill="#fff"/></g>`;
  root.querySelectorAll('.gr-zip').forEach(g => {
    const svg = g.querySelector('svg'), titre = g.querySelector('b');
    const dessiner = ([v]) => {
      const x = 40 + v * 236, ouvre = t => (t < x ? 0 : 44 * (1 - Math.exp(-((t - x) ** 1.4) / 260))), bord = s => Array.from({ length: 37 }, (_, i) => `${i * 8} ${(80 + s * ouvre(i * 8)).toFixed(1)}`);
      let dents = '';
      for (let i = 0; i < 49; i++) { const t = i * 6, o = ouvre(t), s = i % 2 ? 1 : -1; dents += o < 1 ? `<rect x="${t}" y="${75 + (s > 0 ? 1 : -1)}" width="4" height="10" rx="1.5"/>` : `<rect x="${t}" y="${80 + s * o - 4}" width="5" height="8" rx="1.5"/>`; }
      svg.innerHTML = `<defs><clipPath id="gr-zip-c"><path d="M${bord(-1).join('L')}L${bord(1).reverse().join('L')}z"/></clipPath></defs><g clip-path="url(#gr-zip-c)"><path d="M0 0h288v170H0z" fill="#141a40"/>${photo(118, '#ff8a50', -7)}${photo(178, '#1cb5a3', 5)}${photo(238, '#d9d8ff', -4)}</g><g fill="#fff">${dents}</g><g transform="translate(${x} 80)"><path d="M-13-12h18l9 5v14l-9 5h-18z" fill="#ffc531"/><path d="M-9 8h12l3 32q-8 8-17 0z" fill="#fff" stroke="#141a40" stroke-width="2"/><path d="M-4 24h4v10h-4z" fill="#3b66ff"/></g>`;
    };
    g.addEventListener('fx:progress', e => { const v = fxClamp(e.detail.value), p = Math.round(v * 100); g.setAttribute('aria-valuenow', p); titre.textContent = p === 100 ? 'Terminé' : p + ' %'; fxVers(g, [v], 350, dessiner); });
    fxVers(g, [0], 0, dessiner);
  });
}
```

```html demo
<button class="replay" type="button" style="position:absolute;right:28px;top:26px">Rejouer</button>
```

```js demo
(() => { const el = document.querySelector('.gr-zip'); let id; const jouer = () => { let v = 0; clearInterval(id); const dire = () => el.dispatchEvent(new CustomEvent('fx:progress', { detail: { value: v } })); dire(); id = setInterval(() => { v = Math.min(1, v + .05 + Math.random() * .12); dire(); if (v === 1) clearInterval(id); }, 380); }; document.querySelector('.stage > .replay').addEventListener('click', jouer); jouer(); })();
```

**Pièges** : seulement pour regrouper ou compresser : pour un envoi, l'image d'une fermeture n'a pas de sens, prendre ANIM-67.
