# 98. Moulinet

**Essayer** : touche « T1 » pour changer de trimestre.

**Tags** : graphique, tableau de bord

**Quand** : cinq postes de dépense qui évoluent d'une période à l'autre.

**À dire à Claude** : « pinwheel treemap », cinq tuiles autour d'un centre qui se poussent comme un moulin.

**Mouvement mesuré** : les bords glissent ensemble en 0,7 s ; chaque surface suit exactement son pourcentage et aucune tuile ne change de place.

```html
<figure class="gr gr-moulin" style="--fond: #141a40; --encre: #fff"><figcaption>Budget<b>24 000 €</b></figcaption><button class="gr__suite" type="button"></button><div class="gr-moulin__zone"></div></figure>
```

```css
.gr-moulin__zone { position: relative; flex: 1; margin: 6px -2px -2px; } .gr-moulin__zone p { position: absolute; margin: 0; padding: 2px; color: #141a40; font-size: 12px; line-height: 1.15; overflow: hidden; transition: inset .7s cubic-bezier(.5, 0, .2, 1); } .gr-moulin__zone p span { display: block; height: 100%; padding: 4px 8px; border-radius: 9px; background: var(--c); overflow: hidden; white-space: nowrap; } .gr-moulin__zone b { display: block; font-size: 15px; }
@media (prefers-reduced-motion: reduce) { .gr-moulin__zone p { transition: none; } }
```

```js
function initMoulin(root = document) {
  const postes = [['Équipe', '#7d9bff'], ['Publicité', '#ff8a50'], ['Outils', '#ffc531'], ['Trajets', '#1fc3b1'], ['Divers', '#d9d8ff']];
  const trimestres = [[35, 22, 17, 13, 13], [18, 36, 19, 14, 13], [17, 15, 34, 21, 13], [22, 13, 16, 36, 13]];
  // Moulinet : on cherche la coupe a qui donne à chaque tuile sa juste surface.
  const couper = ([p1, p2, p3, p4]) => {
    let mieux = [1e9];
    for (let a = .3; a < .9; a += .001) {
      const b = p1 / a / 100, c = p2 / (1 - a) / 100, d = p4 / (1 - b) / 100, ecart = Math.abs((1 - d) * (1 - c) - p3 / 100);
      if (b < c && d < a && c < 1 && d > 0 && ecart < mieux[0]) mieux = [ecart, a, b, c, d];
    }
    return mieux.slice(1);
  };
  root.querySelectorAll('.gr-moulin').forEach(g => {
    const zone = g.querySelector('.gr-moulin__zone'), bouton = g.querySelector('button');
    zone.innerHTML = postes.map(([nom, c]) => `<p style="--c:${c}"><span><b></b>${nom}</span></p>`).join('');
    let t = 0;
    const montrer = () => {
      const v = trimestres[t], [a, b, c, d] = couper(v), pc = n => n * 100 + '%';
      [[0, 1 - a, 1 - b, 0], [0, 0, 1 - c, a], [c, 0, 0, d], [b, 1 - d, 0, 0], [b, 1 - a, 1 - c, d]].forEach((m, i) => { const p = zone.children[i]; p.style.inset = m.map(pc).join(' '); p.querySelector('b').textContent = v[i] + ' %'; });
      bouton.textContent = `T${t + 1} ›`;
    };
    bouton.addEventListener('click', () => { t = (t + 1) % trimestres.length; montrer(); });
    montrer();
  });
}
```

**Pièges** : marche avec cinq postes, pas plus ; certaines répartitions très déséquilibrées ne tiennent pas dans cette forme, prévoir alors de simples barres. Une tuile sous 8 % n'a plus la place d'afficher son nom.
