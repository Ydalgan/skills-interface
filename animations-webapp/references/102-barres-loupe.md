# 102. Barres loupe

**Essayer** : fais glisser le curseur sous les barres.

**Tags** : graphique, tableau de bord, tactile

**Quand** : un mois de ventes, une année de relevés : beaucoup de barres dans peu de largeur.

**À dire à Claude** : « fisheye bars », les barres grossissent sous le doigt.

**Mouvement mesuré** : la barre choisie s'élargit cinq fois et devient blanche, ses voisines s'écartent ; l'étiquette suit. Le mouvement colle au doigt.

```html
<figure class="gr gr-loupe" style="--fond: #1cb5a3"><figcaption>Ventes par jour<b></b></figcaption><svg viewBox="0 0 256 128" aria-hidden="true"></svg><input type="range" min="1" max="31" value="13" aria-label="Jour de mars"></figure>
```

```css
.gr-loupe input { appearance: none; width: 100%; height: 44px; margin: 0; background: linear-gradient(#141a40, #141a40) center / 100% 2px no-repeat; cursor: grab; } .gr-loupe input::-webkit-slider-thumb { appearance: none; width: 22px; height: 22px; border-radius: 50%; background: #fff; } .gr-loupe input::-moz-range-thumb { width: 22px; height: 22px; border: 0; border-radius: 50%; background: #fff; }
.gr-loupe input:focus-visible { outline: 3px solid #141a40; border-radius: 9px; }
```

```js
function initLoupe(root = document) {
  const ventes = Array.from({ length: 31 }, (_, i) => Math.round(42 + 26 * Math.sin(i * .7) + i * 1.1 + 16 * Math.sin(i * 2.3)) * 10);
  root.querySelectorAll('.gr-loupe').forEach(g => {
    const svg = g.querySelector('svg'), curseur = g.querySelector('input'), titre = g.querySelector('b'), n = ventes.length, haut = Math.max(...ventes);
    const dessiner = ([f]) => {
      const large = ventes.map((_, i) => 1 + 4.5 * Math.exp(-((i - f) ** 2) / .9)), unite = 256 / large.reduce((a, b) => a + b);
      let x = 0, bulle = '', d = '';
      ventes.forEach((v, i) => {
        const w = large[i] * unite, h = v / haut * 96, pres = fxClamp(1.4 - Math.abs(i - f));
        d += `<rect x="${(x + w * .12).toFixed(1)}" y="${(126 - h).toFixed(1)}" width="${(w * .76).toFixed(1)}" height="${h.toFixed(1)}" rx="1.5" fill="color-mix(in srgb, #fff ${pres * 100}%, #141a40)"/>`;
        if (Math.round(f) === i) { const c = fxClamp(x + w / 2, 28, 228); bulle = `<rect x="${c - 27}" y="${Math.max(0, 126 - h - 28)}" width="54" height="22" rx="11" fill="#141a40"/><text x="${c}" y="${Math.max(0, 126 - h - 28) + 15.5}" text-anchor="middle" font-size="13" font-weight="700" style="fill:#fff">${v} €</text>`; }
        x += w;
      });
      svg.innerHTML = d + bulle;
    };
    const montrer = ms => { const i = curseur.value - 1; titre.textContent = `${i + 1} mars`; curseur.setAttribute('aria-valuetext', `${i + 1} mars, ${ventes[i]} €`); fxVers(g, [i], ms, dessiner); };
    curseur.addEventListener('input', () => montrer(160));
    montrer(0);
  });
}
```

**Pièges** : la largeur ne veut rien dire ici, seule la hauteur compte : ne pas utiliser cette loupe quand la largeur porte une donnée.
