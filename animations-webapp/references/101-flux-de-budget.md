# 101. Flux de budget

**Essayer** : touche le mois pour passer au suivant.

**Tags** : graphique, tableau de bord

**Quand** : dépenses par poste, origine et destination d'un montant, temps passé par projet.

**À dire à Claude** : « budget stream », des rubans qui se croisent pour se reclasser chaque mois.

**Mouvement mesuré** : les rubans changent d'épaisseur et se croisent en 0,8 s ; à droite, le plus gros poste est toujours en haut.

```html
<figure class="gr gr-flux" style="--fond: #f6f1ea"><figcaption>Dépenses<b>4 200 €</b></figcaption><button class="gr__suite" type="button"></button><svg viewBox="0 0 256 172" role="img"></svg></figure>
```

```js
function initFlux(root = document) {
  const postes = [['Maison', '#3b66ff'], ['Courses', '#ff8a50'], ['Voyages', '#ffc531'], ['Épargne', '#00a999']];
  const mois = [['Janvier', [1400, 900, 800, 1100]], ['Février', [1300, 800, 1600, 500]], ['Mars', [1200, 1000, 500, 1500]]], h = v => v / 4200 * 118;
  root.querySelectorAll('.gr-flux').forEach(g => {
    const svg = g.querySelector('svg'), b = g.querySelector('button');
    let m = 0;
    const dessiner = v => { // pour chaque poste : montant, puis hauteur d'arrivée
      let gauche = 27;
      svg.innerHTML = '<rect x="0" y="25" width="7" height="122" rx="2" fill="#141a40"/>' + postes.map(([nom, c], i) => {
        const e = h(v[i]), y1 = gauche + e / 2, y2 = v[i + 4]; gauche += e;
        return `<path d="M9 ${y1}C80 ${y1} 92 ${y2} 160 ${y2}" fill="none" stroke="${c}" stroke-width="${e}" opacity=".92"/><rect x="163" y="${y2 - e / 2}" width="5" height="${e}" fill="${c}"/><text x="176" y="${y2}" font-size="14" font-weight="700">${(Math.round(v[i] / 10) * 10).toLocaleString('fr-FR')} €</text><text x="176" y="${y2 + 13}" font-size="11.5">${nom}</text>`;
      }).join('');
    };
    const montrer = ms => {
      const [nom, v] = mois[m], ordre = [0, 1, 2, 3].sort((a, b) => v[b] - v[a]), y = [];
      let haut = 4;
      for (const i of ordre) { y[i] = haut + h(v[i]) / 2; haut += h(v[i]) + 14; }
      b.textContent = nom + ' ›'; svg.setAttribute('aria-label', ordre.map(i => `${postes[i][0]} ${v[i]} €`).join(', '));
      fxVers(g, [...v, ...y], ms, dessiner);
    };
    b.addEventListener('click', () => { m = (m + 1) % mois.length; montrer(800); });
    montrer(0);
  });
}
```

**Pièges** : jusqu'à six rubans ; au-delà, regrouper les petits dans « Autres ». Le total doit rester le même des deux côtés, sinon le dessin ment.
