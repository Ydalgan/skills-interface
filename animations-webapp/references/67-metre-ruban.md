# 67. Mètre ruban

**Essayer** : touche « Rejouer » et regarde le ruban se tirer.

**Tags** : chargement, graphique

**Quand** : envoi de photos, téléchargement, import : dès que l'avancement est connu.

**À dire à Claude** : « tape measure », la barre de progression est un mètre ruban qui se déroule.

**Mouvement mesuré** : le ruban suit l'avancement réel. À 100 %, le boîtier recule, le ruban claque et rentre en 0,25 s.

```html
<div class="ch-metre" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-label="Envoi des photos"><svg viewBox="0 0 280 100" aria-hidden="true"><defs><clipPath id="ch-metre-c"><rect x="60" y="40" width="0" height="60"/></clipPath></defs><g clip-path="url(#ch-metre-c)"><path d="M60 55h206v17H60z" fill="#f4623a"/><g stroke="#1d2452" stroke-width="2.5"><path d="M79 71v-8"/><path d="M88 71v-8"/><path d="M97 71v-8"/><path d="M106 71v-8"/><path d="M115 71v-14"/><path d="M124 71v-8"/><path d="M133 71v-8"/><path d="M142 71v-8"/><path d="M151 71v-8"/><path d="M160 71v-14"/><path d="M169 71v-8"/><path d="M178 71v-8"/><path d="M187 71v-8"/><path d="M196 71v-8"/><path d="M205 71v-14"/><path d="M214 71v-8"/><path d="M223 71v-8"/><path d="M232 71v-8"/><path d="M241 71v-8"/><path d="M250 71v-14"/><path d="M259 71v-8"/></g></g><path class="ch-metre__bout" d="M60 52v28" stroke="#1d2452" stroke-width="7" stroke-linecap="round"/><g class="ch-metre__boite"><rect x="6" y="14" width="62" height="62" rx="15" fill="#1d2452"/><circle cx="37" cy="45" r="18" fill="#f4623a"/><circle class="ch-metre__point" cx="37" cy="34" r="4" fill="#1d2452"/></g></svg><p aria-hidden="true">0 %</p></div>
```

```css
.ch-metre { width: min(300px, 100%); color: #1d2452; } .ch-metre svg { display: block; width: 100%; overflow: visible; }
.ch-metre p { margin: 6px 0 0 8px; font-size: 20px; font-weight: 700; font-variant-numeric: tabular-nums; }
.ch-metre__boite, .ch-metre__point { transform-origin: 37px 45px; } .ch-metre__boite.is-clac { animation: ch-clac .45s; }
@keyframes ch-clac { 30% { translate: -6px -3px; rotate: -9deg; } 60% { translate: 2px; rotate: 3deg; } }
```

```js
// Avancement réel : el.dispatchEvent(new CustomEvent('fx:progress', { detail: { value: 0.42 } }))
function initMetre(root = document) {
  root.querySelectorAll('.ch-metre').forEach(el => {
    const masque = el.querySelector('clipPath rect'), bout = el.querySelector('.ch-metre__bout'), point = el.querySelector('.ch-metre__point'), boite = el.querySelector('.ch-metre__boite'), texte = el.querySelector('p');
    let vu = 0, cible = 0, raf = 0;
    const dessiner = () => { const l = 12 + vu * 192; masque.setAttribute('width', l); bout.style.translate = l + 'px'; point.style.rotate = vu * 720 + 'deg'; };
    const suivre = () => {
      vu += (cible - vu) * (fxReduced() ? 1 : .16);
      if (Math.abs(cible - vu) < .002) vu = cible;
      dessiner();
      raf = vu === cible ? 0 : requestAnimationFrame(suivre);
    };
    const rentrer = () => {
      if (cible < 1) return;
      boite.classList.add('is-clac'); boite.addEventListener('animationend', () => boite.classList.remove('is-clac'), { once: true });
      const debut = performance.now(), pas = t => { vu = Math.max(0, 1 - (t - debut) / fxMs(250) || 0); dessiner(); if (vu > 0) requestAnimationFrame(pas); };
      requestAnimationFrame(pas);
    };
    el.addEventListener('fx:progress', e => {
      cible = fxClamp(e.detail.value);
      el.setAttribute('aria-valuenow', Math.round(cible * 100));
      texte.textContent = cible === 1 ? 'Envoyé' : Math.round(cible * 100) + ' %';
      if (!raf) raf = requestAnimationFrame(suivre);
      if (cible === 1) setTimeout(rentrer, 700);
    });
    dessiner();
  });
}
```

```html demo
<button class="replay" type="button" style="border-color:#1d2452;color:#1d2452">Rejouer</button>
```

```css demo
.stage { background: #ffc531; }
```

```js demo
(() => { const el = document.querySelector('.ch-metre'); let id; const jouer = () => { let v = 0; clearInterval(id); const dire = () => el.dispatchEvent(new CustomEvent('fx:progress', { detail: { value: v } })); dire(); id = setInterval(() => { v = Math.min(1, v + .04 + Math.random() * .12); dire(); if (v === 1) clearInterval(id); }, 260); }; document.querySelector('.stage > .replay').addEventListener('click', jouer); jouer(); })();
```

**Pièges** : brancher sur le vrai avancement, jamais sur une minuterie. Si l'envoi échoue, laisser le ruban où il est et dire quoi faire.
