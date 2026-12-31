# 01. Tableau de bord sombre

**Essayer** : touche les raccourcis de couleur.

**Tags** : tableau de bord, couleur

**Quand** : écran allumé en continu, tableau de bord, suivi de machines ou de mesures, page consultée le soir.

**Reconnaître** : fond presque noir, tuiles à peine plus claires avec un liseré, grands arrondis. Le texte reste blanc ou gris : la couleur vive est réservée aux jauges, courbes et boutons, une par sujet.

**Origine** : la page « Tableau » d'un panneau mural, dans l'esprit de l'appli libre [PhoneBox](https://github.com/ersinkoc/phonebox). Le code est original.

```html
<div class="tb tb-nuit">
  <section class="tu"><p class="tu-grand">10:42</p><p class="tu-doux tu-coupe">Sam. 26 décembre</p></section>
  <section class="tu tb-nuit__jauge">
    <svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="84" pathLength="100" stroke-dasharray="75 100"/><circle cx="100" cy="100" r="84" pathLength="100" stroke-dasharray="46 100"/></svg>
    <p><span class="tu-doux">Coucher</span><b class="tu-moyen">16:58</b></p>
  </section>
  <section class="tu">
    <div class="tu-ligne"><p class="tb-nuit__jour"><b>26</b></p><p><b class="tu-texte tu-coupe">Déjeuner</b><span class="tu-doux tu-coupe">à 12:30</span></p></div>
    <i class="tb-nuit__barre" style="--part: 62%"></i>
  </section>
  <section class="tu tb-nuit__raccourcis">
    <button type="button" aria-pressed="false" aria-label="Agenda" style="--vif: #42e6d5"><svg viewBox="0 0 32 32" aria-hidden="true"><rect x="4" y="6" width="24" height="22" rx="4"/><path d="M4 13h24M11 3v6M21 3v6"/></svg></button>
    <button type="button" aria-pressed="true" aria-label="Listes" style="--vif: #5bf09b"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M4 9l3 3 5-6M4 22l3 3 5-6M17 10h11M17 23h11"/></svg></button>
    <button type="button" aria-pressed="false" aria-label="Photos" style="--vif: #ff6b9a"><svg viewBox="0 0 32 32" aria-hidden="true"><rect x="3" y="6" width="26" height="20" rx="4"/><path d="M4 23l8-8 6 6 4-4 6 6"/></svg></button>
    <button type="button" aria-pressed="false" aria-label="Éteindre" style="--vif: #a78bff"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 4v11M9 8a10 10 0 1 0 14 0"/></svg></button>
  </section>
</div>
```

```css
.tb-nuit { --page: #05070d; --tuile: linear-gradient(#111927, #0b101a); --encre: #f4f7ff; --doux: #a3b0c8; --trait: #263148; --rayon: 20px; }
.tb-nuit .tu { border: 1px solid var(--trait); }
.tb-nuit__jauge { justify-items: center; padding: 6px; text-align: center; }
.tb-nuit__jauge > * { grid-area: 1 / 1; align-self: center; }
.tb-nuit__jauge svg { height: 100cqh; max-width: 100cqw; transform: translateY(5%) rotate(135deg); fill: none; stroke: var(--trait); stroke-width: 13; stroke-linecap: round; }
.tb-nuit__jauge circle:last-child { stroke: #ff9f4d; filter: drop-shadow(0 0 7px #ff9f4d59); }
.tb-nuit__jauge .tu-moyen { font-size: clamp(22px, 24cqh, 58px); }
.tb-nuit__jour { flex: none; display: grid; place-items: center; width: clamp(42px, 46cqh, 92px); aspect-ratio: 1; border-radius: 12px; background: #7ab8ff; color: #0d1b26; font-size: clamp(22px, 24cqh, 48px); }
.tb-nuit__barre { display: block; height: 7px; margin-top: 8px; border-radius: 99px; background: linear-gradient(#ff6b9a, #ff6b9a) 0 / var(--part) 100% no-repeat var(--trait); }
.tb-nuit__raccourcis { grid-template: repeat(2, minmax(0, 1fr)) / repeat(2, minmax(0, 1fr)); align-content: stretch; gap: 8px; padding: 8px; }
.tb-nuit__raccourcis button { display: grid; place-items: center; border: 1px solid color-mix(in srgb, var(--vif) 38%, #0e1420); border-radius: 12px; background: color-mix(in srgb, var(--vif) 20%, #0e1420); color: var(--vif); }
.tb-nuit__raccourcis button[aria-pressed=true] { background: var(--vif); color: #0e1420; }
.tb-nuit__raccourcis svg { width: 28px; fill: none; stroke: currentColor; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
```

```js
function initTableauSombre(root = document) {
  root.querySelectorAll('.tb-nuit__raccourcis button').forEach(b => b.addEventListener('click', () => b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true')));
}
```

**Pièges** : pas plus de cinq couleurs vives, sinon plus rien ne ressort. La lueur se pose sur le trait de la jauge, jamais sur le texte. Sur un écran bon marché, des tuiles trop proches du noir disparaissent : garder le liseré. Des raccourcis sans nom visible demandent un `aria-label`, et un nom écrit dès que la place le permet.
