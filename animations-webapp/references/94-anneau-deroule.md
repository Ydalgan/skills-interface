# 94. Anneau qui se déroule

**Essayer** : touche « En barre », puis « En anneau ».

**Tags** : graphique, tableau de bord

**Quand** : répartition en trois à cinq parts, quand on veut l'effet de l'anneau et la précision de la barre.

**À dire à Claude** : « rollout donut », l'anneau se déroule comme un tapis.

**Mouvement mesuré** : la barre se pose de gauche à droite pendant que le reste de l'anneau roule devant elle, 0,9 s. Les pourcentages apparaissent ensuite dessous.

```html
<figure class="gr gr-anneau" style="--fond: #f6f1ea"><figcaption>Origine des visites<b>48,2 k</b></figcaption><button class="gr__suite" type="button">En barre</button><svg viewBox="0 0 256 170" role="img" aria-label="Recherche 42 %, réseaux 27 %, direct 19 %, e-mail 12 %"></svg></figure>
```

```js
function initAnneau(root = document) {
  const parts = [['Recherche', 42, '#3b66ff'], ['Réseaux', 27, '#ff8a50'], ['Direct', 19, '#ffc531'], ['E-mail', 12, '#00a999']];
  root.querySelectorAll('.gr-anneau').forEach(g => {
    const svg = g.querySelector('svg'), b = g.querySelector('button');
    let barre = false;
    const dessiner = ([k]) => {
      const R = 52 + (35 - 52) * k, L = 2 * Math.PI * R, bas = 132 + (84 - 132) * k, x0 = 128 + (18 - 128) * k; // la partie posée est droite, le reste est encore un cercle
      const point = s => { const r = s - k * L; if (r <= 0) return [x0 + s, bas]; const a = r / R; return [x0 + k * L + R * Math.sin(a), bas - R + R * Math.cos(a)]; };
      let s = 0, d = '';
      for (const [nom, p, couleur] of parts) {
        const de = s * L + 1, a = (s + p / 100) * L - 1, n = 24, pts = Array.from({ length: n + 1 }, (_, i) => point(de + (a - de) * i / n).map(v => v.toFixed(1)).join(' '));
        d += `<path d="M${pts.join('L')}" fill="none" stroke="${couleur}" stroke-width="${26 + k * 4}"/><g opacity="${fxClamp(k * 5 - 4)}"><text x="${p < 15 ? 238 : 18 + s * 220}" text-anchor="${p < 15 ? 'end' : 'start'}" y="122" font-weight="700" font-size="12">${p} %</text><text x="${p < 15 ? 238 : 18 + s * 220}" text-anchor="${p < 15 ? 'end' : 'start'}" y="138" font-size="11">${nom}</text></g>`;
        s += p / 100;
      }
      svg.innerHTML = d + `<g opacity="${fxClamp(1 - k * 5)}" text-anchor="middle"><text x="128" y="86" font-weight="700" font-size="22">42 %</text><text x="128" y="103" font-size="12">Recherche</text></g>`;
    };
    b.addEventListener('click', () => { barre = !barre; b.textContent = barre ? 'En anneau' : 'En barre'; fxVers(g, [+barre], 900, dessiner); });
    fxVers(g, [0], 0, dessiner);
  });
}
```

**Pièges** : au-delà de cinq parts, l'anneau ne se lit plus : commencer directement par la barre. Les chiffres viennent des données, pas du dessin.
