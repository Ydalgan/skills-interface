# 96. Lamelles qui pivotent

**Essayer** : touche « Suivant ».

**Tags** : graphique, tableau de bord

**Quand** : tableau de bord où une seule carte montre tour à tour plusieurs mesures.

**À dire à Claude** : « flip slats », la carte est faite de lamelles qui pivotent, comme un panneau d'affichage.

**Mouvement mesuré** : douze lamelles pivotent de gauche à droite à 45 ms d'écart ; le graphique change de forme et de couleur avec elles.

```html
<figure class="gr gr-lames" style="--fond: #ff8a50"><button class="gr__suite" type="button">Suivant ›</button><div class="gr-lames__lot" role="img"></div></figure>
```

```css
.gr.gr-lames { padding: 0; overflow: hidden; } .gr-lames__lot { display: flex; width: 100%; height: 100%; } .gr-lames i { flex: 1; font-style: normal; overflow: hidden; margin-right: -.5px; } .gr-lames svg { display: block; width: 1200%; height: 100%; margin-left: calc(var(--i) * -100%); }
```

```js
function initLames(root = document) {
  const mois = [...'JFMAMJJASOND'], x = i => 24 + i * 21.8;
  const cadre = (fond, titre, valeur, corps) => `<svg viewBox="0 0 288 256" preserveAspectRatio="none"><path d="M0 0h288v256H0z" fill="${fond}"/><g fill="#141a40"><text x="18" y="30" font-size="14" font-weight="600">${titre}</text><text x="18" y="60" font-size="26" font-weight="700">${valeur}</text>${corps}${mois.map((m, i) => `<text x="${x(i)}" y="240" text-anchor="middle" font-size="11">${m}</text>`).join('')}</g></svg>`;
  const v = [[20, 34, 48, 44, 62, 78, 90, 84, 96, 90, 112, 124], [40, 46, 38, 52, 66, 60, 74, 88, 82, 98, 108, 126], [44, 36, 60, 54, 76, 70, 88, 64, 82, 78, 118, 100]], y = n => 222 - n;
  const courbe = v[1].map((n, i) => `${i ? 'L' : 'M'}${x(i)} ${y(n)}`).join('');
  const faces = [
    ['Nouveaux clients, 3 648', cadre('#ff8a50', 'Nouveaux clients', '3 648', v[0].map((n, i) => `<path d="M${x(i)} 222V${y(n)}" stroke="#141a40" stroke-width="2.5"/><circle cx="${x(i)}" cy="${y(n)}" r="5" fill="#fff"/>`).join(''))],
    ['Chiffre d’affaires, 84 200 €', cadre('#7d9bff', 'Chiffre d’affaires', '84 200 €', `<path d="${courbe}V222H${x(0)}z" fill="#fff" fill-opacity=".45"/><path d="${courbe}" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"/>`)],
    ['Commandes, 1 920', cadre('#ffc531', 'Commandes', '1 920', v[2].map((n, i) => `<rect x="${x(i) - 6}" y="${y(n)}" width="12" height="${n}" rx="3" fill="${n === 118 ? '#f0532d' : '#141a40'}"/>`).join(''))],
  ];
  root.querySelectorAll('.gr-lames').forEach(g => {
    const lot = g.querySelector('.gr-lames__lot'), lames = Array.from({ length: 12 }, (_, i) => { const l = document.createElement('i'); l.style.setProperty('--i', i); lot.append(l); return l; });
    let f = 0;
    const poser = l => { l.innerHTML = faces[f][1]; };
    lames.forEach(poser); lot.setAttribute('aria-label', faces[0][0]);
    g.querySelector('button').addEventListener('click', () => {
      f = (f + 1) % faces.length; lot.setAttribute('aria-label', faces[f][0]);
      lames.forEach((l, i) => {
        if (fxReduced()) return poser(l);
        l.getAnimations().forEach(a => a.cancel());
        l.animate({ scale: ['1 1', '0 1'] }, { duration: 170, delay: i * 45, easing: 'ease-in', fill: 'forwards' }).finished.then(a => { poser(l); a.cancel(); l.animate({ scale: ['0 1', '1 1'] }, { duration: 200, easing: 'ease-out' }); }).catch(() => {});
      });
    });
  });
}
```

**Pièges** : pour comparer deux mesures, les montrer côte à côte : ici l'une remplace l'autre. Le dessin est copié douze fois, garder des graphiques légers.
