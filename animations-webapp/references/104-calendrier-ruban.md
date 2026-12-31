# 104. Ruban du calendrier

**Essayer** : touche le bouton pour changer de dates.

**Tags** : graphique, formulaire

**Quand** : réservation, congés, location, planning de chantier.

**À dire à Claude** : « ribbon calendar », le ruban glisse de semaine en semaine sans se couper.

**Mouvement mesuré** : le ruban avance le long des jours en 0,8 s ; arrivé en fin de ligne, il ressort au début de la suivante.

```html
<figure class="gr gr-ruban" style="--fond: #141a40; --encre: #fff"><figcaption>Votre séjour<b role="status"></b></figcaption><button class="gr__suite" type="button"></button><svg viewBox="0 0 256 174" aria-hidden="true"></svg></figure>
```

```js
function initRubanDates(root = document) {
  const sejours = [[3, 6], [12, 16], [24, 27]], jours = 31; // le mois commence un lundi
  root.querySelectorAll('.gr-ruban').forEach(g => {
    const svg = g.querySelector('svg'), b = g.querySelector('button'), titre = g.querySelector('b'), pas = 256 / 7, y = r => 42 + r * 29;
    let s = 0;
    const dessiner = ([de, a]) => {
      const bandes = [0, 1, 2, 3, 4].map(r => {
        const x1 = Math.max(de - 1 - r * 7, -.5), x2 = Math.min(a - r * 7, 7.5);
        return x2 > x1 + .05 ? `<rect x="${(x1 * pas + 3).toFixed(1)}" y="${y(r) - 12}" width="${Math.max(0, (x2 - x1) * pas - 6).toFixed(1)}" height="24" rx="12" fill="#ffc531"/>` : '';
      }).join('');
      svg.innerHTML = bandes + [...'LMMJVSD'].map((j, i) => `<text x="${(i + .5) * pas}" y="14" text-anchor="middle" font-size="12" style="fill:#b9bee6">${j}</text>`).join('')
        + Array.from({ length: jours }, (_, i) => { const pris = i + 1 >= de - .5 && i + 1 <= a + .5; return `<text x="${(i % 7 + .5) * pas}" y="${y(i / 7 | 0) + 4.5}" text-anchor="middle" font-size="13" font-weight="${pris ? 700 : 500}" style="fill:${pris ? '#141a40' : '#fff'}">${i + 1}</text>`; }).join('');
    };
    const montrer = ms => { const [de, a] = sejours[s]; titre.textContent = `Du ${de} au ${a} mars`; b.textContent = `${a - de} nuits ›`; fxVers(g, [de, a], ms, dessiner); };
    b.addEventListener('click', () => { s = (s + 1) % sejours.length; montrer(800); });
    montrer(0);
  });
}
```

**Pièges** : c'est un affichage. Pour laisser choisir les dates, faire de chaque jour un vrai bouton d'au moins 40 px.
