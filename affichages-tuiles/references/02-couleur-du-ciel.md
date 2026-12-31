# 02. Couleur du ciel

**Essayer** : touche le soleil pour passer du jour au crépuscule, puis à la nuit.

**Tags** : tableau de bord, couleur

**Quand** : page d'accueil, météo, écran partagé à la maison ou au bureau, tout ce qui doit rester clair et familier.

**Reconnaître** : une seule couleur pleine pour toute la page, qui suit l'heure. L'heure et le soleil sont écrits directement dessus, sans tuile. Le reste est posé sur des tuiles blanches peu arrondies, qui s'assombrissent la nuit.

**Origine** : le premier style du panneau mural, réglage « Classique ».

```html
<div class="tb tb-ciel" data-ciel="jour">
  <section class="tu tb-ciel__nu"><p class="tu-grand">10:42</p><p class="tu-coupe">Sam. 26 décembre</p></section>
  <section class="tu"><div class="tu-ligne"><svg class="tu-picto" viewBox="0 0 64 64" aria-hidden="true"><circle cx="25" cy="25" r="12" fill="var(--soleil)"/><path d="M20 52a11 11 0 0 1-1-22 16 16 0 0 1 30-3 12.5 12.5 0 0 1 1 25Z" fill="var(--nuage)"/></svg><b class="tu-moyen">6°</b></div><p class="tu-doux tu-coupe">Paris, éclaircies</p></section>
  <button class="tu tb-ciel__nu" type="button" aria-label="Changer le moment de la journée">
    <svg class="tb-ciel__arc" viewBox="0 0 200 84" aria-hidden="true"><path d="M16 66A84 52 0 0 1 184 66" stroke-dasharray="1 7"/><path d="M2 66h196"/><circle r="11"/></svg>
    <span class="tb-ciel__heures"><b>08:43</b><b>16:58</b></span>
  </button>
  <section class="tu"><p><b class="tu-texte tu-coupe">Déjeuner</b><span class="tu-doux">12:30</span></p><p><b class="tu-texte tu-coupe">Cinéma</b><span class="tu-doux">17:00</span></p></section>
</div>
```

```css
.tb-ciel { --page: #1767a8; --rayon: 8px; transition: background-color .6s; }
.tb-ciel[data-ciel=crepuscule] { --page: #b8472a; }
.tb-ciel[data-ciel=nuit] { --page: #0c2138; --tuile: #16304a; --encre: #f3f7fa; --doux: #a9bccb; --trait: #2d4a66; --nuage: #c3d2de; }
.tb-ciel .tu { transition: background-color .6s, color .6s; }
.tb-ciel .tb-ciel__nu { background: none; color: #fff; padding: 4px; }
.tb-ciel__arc { width: 100%; max-height: 66cqh; fill: none; stroke: #fff; stroke-width: 2.5; stroke-linecap: round; overflow: visible; }
.tb-ciel__arc circle { fill: var(--soleil); stroke: none; transform: translate(72px, 17px); transition: transform .6s, opacity .3s; }
[data-ciel=crepuscule] .tb-ciel__arc circle { transform: translate(178px, 53px); }
[data-ciel=nuit] .tb-ciel__arc circle { transform: translate(190px, 78px); opacity: 0; }
.tb-ciel__heures { display: flex; justify-content: space-between; font-size: clamp(15px, 16cqh, 34px); font-variant-numeric: tabular-nums; }
@media (prefers-reduced-motion: reduce) { .tb-ciel, .tb-ciel .tu, .tb-ciel__arc circle { transition: none; } }
```

```js
// Moment de la journée, en minutes depuis minuit. Le crépuscule dure 25 minutes avant et après.
function momentDuCiel(maintenant, lever, coucher) {
  if (Math.min(Math.abs(maintenant - lever), Math.abs(maintenant - coucher)) <= 25) return 'crepuscule';
  return maintenant > lever && maintenant < coucher ? 'jour' : 'nuit';
}
function initCiel(root = document) {
  const moments = ['jour', 'crepuscule', 'nuit'];
  root.querySelectorAll('.tb-ciel').forEach(p => p.querySelector('button')?.addEventListener('click', () => { p.dataset.ciel = moments[(moments.indexOf(p.dataset.ciel) + 1) % 3]; }));
}
```

**Pièges** : vérifier le contraste du texte posé sur le ciel pour les trois couleurs, pas seulement le jour. Les heures de lever et de coucher viennent de la météo : sans elles, rester sur « jour ». Ne pas ajouter de dégradé : la couleur pleine fait tout le style.
