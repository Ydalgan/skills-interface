# 32. Tunnel

**Essayer** : fais défiler pour avancer dans le tunnel.

**Tags** : 3D, défilement, haut de page

**Quand** : transition spectaculaire entre deux parties d'un site, mur de réalisations, page d'année écoulée. À éviter si le public est sensible au mouvement.

**Mouvement mesuré** : le défilement fait avancer dans un cylindre tapissé d'images qui grandissent en approchant et sortent par les bords. À la fin, tout s'éclaircit et laisse place à la suite.

```html
<div class="fx-view" tabindex="0" role="region" aria-label="Tunnel d'images"><div class="fx-tunnel"><div class="fx-tunnel__vue"><canvas aria-hidden="true"></canvas><p>Et maintenant, la suite</p></div></div></div>
```

```css
.fx-tunnel { height: 1500px; }
.fx-tunnel__vue { position: sticky; top: 0; display: grid; place-items: center; height: 250px; overflow: hidden; background: #fff; }
.fx-tunnel__vue > * { grid-area: 1 / 1; }
.fx-tunnel canvas { width: 100%; height: 100%; opacity: calc(1 - var(--fin, 0)); }
.fx-tunnel p { margin: 0; font-size: 20px; font-weight: 700; color: #16181d; opacity: var(--fin, 0); }
```

```js
function initTunnel(root = document, couleurs = ['#16181d', '#2447e6', '#f2c230', '#1f9d5b', '#e2512f', '#8a4fe0', '#e8e6df', '#3b4048', '#f3a7bd']) {
  root.querySelectorAll('.fx-tunnel').forEach(el => {
    const vue = el.querySelector('.fx-tunnel__vue'), c = el.querySelector('canvas'), ctx = c.getContext('2d'), PARTS = 18, ANNEAUX = 16;
    let but = 0, z = 0, w = 0, h = 0, dessine = -1;
    const hasard = (a, b) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
    new ResizeObserver(() => { const d = Math.min(devicePixelRatio, 2); w = vue.clientWidth; h = vue.clientHeight; c.width = w * d; c.height = h * d; ctx.setTransform(d, 0, 0, d, 0, 0); dessine = -1; if (fxReduced()) tracer(); }).observe(vue);
    fxScroll(el, p => { but = p * 26; vue.style.setProperty('--fin', fxClamp((p - .85) / .12)); if (fxReduced()) { vue.style.setProperty('--fin', p > .5 ? 1 : 0); } });
    function tracer() {
      if (Math.abs(z - dessine) < .0005) return;
      dessine = z; ctx.clearRect(0, 0, w, h);
      const R = Math.hypot(w, h) * .36, tour = z * .05;
      for (let k = ANNEAUX; k >= 0; k--) {
        const n = Math.floor(z) + k, pres = Math.max(n - z, .02) * .5 + .25, loin = pres + .5, r1 = R / pres, r2 = R / loin;
        if (r2 > R * 5) continue;
        for (let s = 0; s < PARTS; s++) {
          const v = hasard(n, s);
          if (v < .12) continue;
          const a = tour + (s + (n % 2) / 2) * 2 * Math.PI / PARTS, b = a + 2 * Math.PI / PARTS - .012;
          ctx.globalAlpha = fxClamp(1.15 - k / ANNEAUX); ctx.fillStyle = couleurs[Math.floor(v * 97) % couleurs.length];
          ctx.beginPath(); ctx.arc(w / 2, h / 2, r1, a, b); ctx.arc(w / 2, h / 2, r2 * 1.02, b, a, true); ctx.fill();
        }
      }
      ctx.globalAlpha = 1;
    }
    if (!fxReduced()) fxLoop(vue, dt => { z += (but - z) * (1 - Math.exp(-dt * 7)); tracer(); });
  });
}
```

**Pièges** : cet effet peut donner le vertige : avec « réduire les animations », le tunnel reste immobile et un fondu le remplace. Ici les tuiles sont des couleurs ; pour de vraies images collées aux parois, il faut WebGL. Prévoir un lien pour passer directement à la suite.
