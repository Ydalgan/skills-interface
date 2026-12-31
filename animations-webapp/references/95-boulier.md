# 95. Boulier

**Essayer** : touche « Semaine 1 » pour passer à la suivante.

**Tags** : graphique, tableau de bord

**Quand** : petites quantités par jour : réservations, visites, interventions.

**À dire à Claude** : « abacus bars », des perles qui glissent sur des tiges.

**Mouvement mesuré** : les perles tombent ou remontent l'une après l'autre, à 30 ms d'écart ; la meilleure journée devient jaune.

```html
<figure class="gr gr-boulier" style="--fond: #3b66ff; --encre: #fff"><figcaption>Réservations<b></b></figcaption><button class="gr__suite" type="button"></button><svg viewBox="0 0 256 170" role="img"></svg></figure>
```

```css
.gr-boulier rect { transition: translate .45s cubic-bezier(.3, 0, .2, 1.15), fill .3s; transition-delay: calc(var(--i) * 30ms); }
@media (prefers-reduced-motion: reduce) { .gr-boulier rect { transition: none; } }
```

```js
function initBoulier(root = document) {
  const jours = ['L', 'M', 'M', 'J', 'V'], semaines = [[4, 6, 3, 7, 5], [6, 3, 5, 4, 8], [3, 5, 8, 6, 5]]; // en dizaines
  root.querySelectorAll('.gr-boulier').forEach(g => {
    const svg = g.querySelector('svg'), b = g.querySelector('button'), total = g.querySelector('b');
    let s = 0;
    svg.innerHTML = `<path d="M10 144h236" stroke="#fff" stroke-width="2"/>` + jours.map((j, x) => `<path d="M${36 + x * 46} 6v138" stroke="#ffffff66" stroke-width="2"/>${Array.from({ length: 9 }, (_, i) => `<rect x="${18 + x * 46}" width="36" height="10" rx="5" style="--i:${i}"/>`).join('')}<text x="${36 + x * 46}" y="163" text-anchor="middle" font-size="13" style="fill:#fff">${j}</text>`).join('');
    const perles = [...svg.querySelectorAll('rect')];
    const montrer = () => {
      const v = semaines[s], haut = Math.max(...v);
      perles.forEach((p, k) => { const x = k / 9 | 0, i = k % 9, prise = i < v[x]; p.style.translate = `0 ${prise ? 132 - i * 11.5 : 6 + (8 - i) * 11.5 - 6}px`; p.style.fill = prise ? (v[x] === haut ? '#ffc531' : '#fff') : '#ffffff40'; });
      total.textContent = v.reduce((a, c) => a + c) * 10; b.textContent = `Semaine ${s + 1} ›`;
      svg.setAttribute('aria-label', v.map((n, i) => `${['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi'][i]} ${n * 10}`).join(', '));
    };
    b.addEventListener('click', () => { s = (s + 1) % semaines.length; montrer(); });
    montrer();
  });
}
```

**Pièges** : une perle vaut dix : l'écrire si le total ne suffit pas à le comprendre. Au-delà de neuf perles, changer l'unité.
