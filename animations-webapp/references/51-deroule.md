# 51. Bouton qui déroule sa piste

**Essayer** : touche le rouleau.

**Tags** : interrupteur, ludique

**Quand** : page d'accueil, démonstration, interrupteur vedette. Un par écran.

**À dire à Claude** : « roll out », le bouton déroule sa propre piste.

**Mouvement mesuré** : enroulée autour du bouton, la piste se déroule au sol pendant qu'il roule, en 0,6 s. Au retour, il la rembobine.

```html
<button class="it it-deroule" type="button" role="switch" aria-checked="false" aria-label="Lecture automatique"><svg viewBox="0 0 160 74" aria-hidden="true"><path d="M24 66H152" class="it-deroule__ombre"/><path class="it-deroule__tapis"/><circle r="17" fill="#fff" stroke-width="3"/></svg></button>
```

```css
.it-deroule { color: #b9b7b1; transition: color .4s; } .it-deroule[aria-checked=true] { color: #45290a; }
.it-deroule path { fill: none; stroke: currentColor; stroke-width: 9; stroke-linecap: round; } .it-deroule circle { stroke: currentColor; }
.it-deroule .it-deroule__ombre { opacity: .22; }
```

```js
function initDeroule(root = document) {
  root.querySelectorAll('.it-deroule').forEach(b => {
    const tapis = b.querySelector('.it-deroule__tapis'), rond = b.querySelector('circle');
    let p = b.getAttribute('aria-checked') === 'true' ? 1 : 0, raf = 0;
    const dessiner = () => {
      const reste = .12 + (1 - p) * 1.35, sol = 66, n = 48; // tours encore enroulés
      const r = a => 22 + a * 6.5, x = 44 + p * 90, y = sol - r(reste);
      const pts = Array.from({ length: n + 1 }, (_, i) => { const a = i / n * reste, rayon = r(reste - a), t = Math.PI / 2 - a * 2 * Math.PI; return `${(x + rayon * Math.cos(t)).toFixed(1)} ${(y + rayon * Math.sin(t)).toFixed(1)}`; });
      tapis.setAttribute('d', `M24 ${sol}H${x.toFixed(1)}L${pts.join('L')}`);
      rond.setAttribute('cx', x); rond.setAttribute('cy', y);
    };
    b.addEventListener('fx:change', e => {
      const de = p, a = e.detail.on ? 1 : 0, debut = performance.now(), duree = fxReduced() ? 1 : 600;
      cancelAnimationFrame(raf);
      const pas = t => { const k = Math.min(1, Math.max(0, (t - debut) / duree)), e = k < .5 ? 2 * k * k : 1 - (2 - 2 * k) ** 2 / 2; p = de + (a - de) * e; dessiner(); if (k < 1) raf = requestAnimationFrame(pas); };
      raf = requestAnimationFrame(pas);
    });
    dessiner();
  });
}
```

```css demo
.stage { background: #f6f6f3; transition: background .4s; } .stage:has([aria-checked=true]) { background: #ffc648; }
```

**Pièges** : la forme ne ressemble plus à un interrupteur : à côté d'un libellé clair, jamais seul. Trop travaillé pour une liste de réglages.
