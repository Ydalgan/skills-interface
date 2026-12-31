# 114. Coupon qu'on déchire

**Essayer** : touche « Appliquer ».

**Tags** : confirmation, formulaire, ludique

**Quand** : panier, inscription, offre de lancement.

**À dire à Claude** : « promo code », le bouton du coupon se déchire et le total descend.

**Mouvement mesuré** : le bout orange pivote, tombe et disparaît en 0,45 s ; une coche prend sa place et le total défile jusqu'au nouveau prix en 0,7 s.

```html
<div class="mi-promo"><span class="mi-promo__gain" role="status"></span><b></b><div class="mi-promo__coupon"><span>ETE20</span><i aria-hidden="true">✓</i><button type="button">Appliquer</button></div></div>
```

```css
.mi-promo { display: grid; justify-items: center; width: min(280px, 100%); padding: 20px 16px 16px; border-radius: 24px; background: #fff; color: #3d1d06; text-align: center; } .mi-promo b { font-size: 42px; line-height: 1.15; letter-spacing: -.02em; font-variant-numeric: tabular-nums; } .mi-promo__gain { min-height: 21px; color: #a34700; font-size: 15px; font-weight: 700; }
.mi-promo__coupon { position: relative; display: flex; align-items: center; justify-content: center; width: 100%; height: 52px; margin-top: 14px; border-radius: 14px; background: #ffeee0; font-weight: 700; letter-spacing: .04em; } .mi-promo__coupon span { translate: -52px; transition: translate .35s var(--fx-out) .15s; } .mi-promo i { position: absolute; left: calc(50% + 36px); display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; background: #c25700; color: #fff; font-size: 13px; font-style: normal; scale: 0; }
.mi-promo button { position: absolute; inset: 0 0 0 auto; width: 112px; border: 0; background: #f58a1f; color: #2b1200; font: inherit; letter-spacing: 0; cursor: pointer; border-radius: 0 14px 14px 0; transform-origin: 0 100%; -webkit-mask: radial-gradient(circle 4px at 0 6.5px, #0000 96%, #000) 0 0 / 100% 13px; mask: radial-gradient(circle 4px at 0 6.5px, #0000 96%, #000) 0 0 / 100% 13px; }
.mi-promo.is-pris span { translate: -6px; } .mi-promo.is-pris .mi-promo__gain { translate: 0; } .mi-promo.is-pris i { scale: 1; transition: scale .4s var(--fx-spring) .35s; } .mi-promo.is-pris button { visibility: hidden; animation: mi-dechire .45s ease-in; }
@keyframes mi-dechire { 0% { visibility: visible; } 30% { rotate: 9deg; translate: 3px; } 100% { visibility: visible; rotate: 24deg; translate: 26px 90px; opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .mi-promo * { transition: none !important; animation: none !important; } }
```

```js
// L'application vérifie le code avec e.detail.waitUntil(promesse) : le nouveau total, ou rien si le code est refusé.
function initPromo(root = document) {
  root.querySelectorAll('.mi-promo').forEach(el => {
    const total = el.querySelector('b'), gain = el.querySelector('.mi-promo__gain'), b = el.querySelector('button'), euros = v => v.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' €';
    const avant = +(el.dataset.total ?? 80);
    fxVers(el, [avant], 0, ([v]) => { total.textContent = euros(v); }); gain.textContent = 'Total';
    b.addEventListener('click', async () => {
      b.disabled = true;
      const apres = await fxAction(el, { code: el.querySelector('.mi-promo__coupon span').textContent });
      b.disabled = false;
      if (apres === undefined) { gain.textContent = 'Ce code n’est plus valable'; return; }
      el.classList.add('is-pris'); gain.textContent = `Tu économises ${euros(avant - apres)}`;
      fxVers(el, [apres], 700, ([v]) => { total.textContent = euros(v); });
    });
  });
}
```

```html demo
<button class="replay" type="button" style="border-color:#3d1d06;color:#3d1d06">Recommencer</button>
```

```css demo
.stage { background: #ffd3b0; }
```

```js demo
(() => { const p = document.querySelector('.mi-promo'); p.addEventListener('fx:action', e => e.detail.waitUntil(Promise.resolve(64))); document.querySelector('.stage > .replay').addEventListener('click', () => { p.classList.remove('is-pris'); p.querySelector('.mi-promo__gain').textContent = 'Total'; fxVers(p, [80], 0, ([v]) => { p.querySelector('b').textContent = v.toFixed(2).replace('.', ',') + ' €'; }); }); })();
```

**Pièges** : le prix affiché vient du serveur, jamais d'un calcul fait dans la page. Pas de fausse urgence ni de prix de départ gonflé.
