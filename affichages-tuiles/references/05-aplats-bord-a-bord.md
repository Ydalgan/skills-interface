# 05. Aplats bord à bord

**Essayer** : coche une ligne de la liste.

**Tags** : tableau de bord, couleur, mise en page

**Quand** : planning, semaine, tableau partagé, écran dense où chaque pixel compte.

**Reconnaître** : aucune marge entre les tuiles, aucun arrondi, aucune ombre. Ce sont les fonds qui séparent : bandeau bleu marine, jour en cours jaune, listes bleu pâle. Seuls les événements sont des étiquettes arrondies, une couleur par personne.

**Origine** : maquette 3 du panneau mural, devenue sa page « Famille ».

```html
<div class="tb tb-aplats">
  <header class="tb-aplats__bandeau"><b>10:42</b><span class="tb-aplats__noms"><i style="--c: #1f56c9">Alex</i><i style="--c: #b81f6b">Nina</i><i style="--c: #0a716b">Léo</i></span></header>
  <div class="tb-aplats__jours">
    <section class="est-aujourdhui"><h3>Auj. <b>26</b></h3><p style="--c: #1f56c9"><time>12:30</time>Déjeuner</p><p style="--c: #0a716b"><time>17:00</time>Cinéma</p></section>
    <section><h3>Dim. <b>27</b></h3><p style="--c: #b81f6b"><time>10:00</time>Piscine</p></section>
    <section><h3>Lun. <b>28</b></h3><p style="--c: #0a716b"><time>14:00</time>Judo</p></section>
  </div>
  <section class="tb-aplats__liste" aria-label="Courses">
    <button type="button" aria-pressed="true"><svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="7"/><path d="M9 16.5l5 5 9.5-11"/></svg><span>Pain</span></button>
    <button type="button" aria-pressed="false"><svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="7"/><path d="M9 16.5l5 5 9.5-11"/></svg><span>Lait</span></button>
    <button type="button" aria-pressed="false"><svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="7"/><path d="M9 16.5l5 5 9.5-11"/></svg><span>Café</span></button>
  </section>
</div>
```

```css
.tb-aplats { --page: #fff; --encre: #14213a; --trait: #d3d9e3; --jour: #ffe15a; --pale: #e4ecfb; grid-template: 56px minmax(0, 1fr) 56px / minmax(0, 1fr); gap: 0; padding: 0; }
.tb-aplats__bandeau { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 0 12px; background: var(--encre); color: #fff; }
.tb-aplats__bandeau > b { font-size: 36px; font-weight: 800; letter-spacing: -.04em; font-variant-numeric: tabular-nums; }
.tb-aplats__noms { display: flex; gap: 5px; }
.tb-aplats__noms i { padding: 4px 10px; border-radius: 99px; background: var(--c); font-size: 13px; font-style: normal; font-weight: 700; }
.tb-aplats__jours { display: grid; grid-template-columns: 1.25fr 1fr 1fr; }
.tb-aplats__jours section { display: grid; align-content: start; gap: 6px; padding: 8px 6px; border-right: 1px solid var(--trait); overflow: hidden; }
.tb-aplats__jours section:last-child { border: 0; }
.tb-aplats__jours .est-aujourdhui { background: var(--jour); }
.tb-aplats h3 { display: flex; align-items: baseline; justify-content: space-between; padding: 0 3px; font-size: 14px; font-weight: 600; }
.tb-aplats h3 b { font-size: 26px; font-weight: 800; line-height: 1; letter-spacing: -.03em; }
.tb-aplats__jours p { padding: 5px 8px; border-radius: 7px; background: var(--c); color: #fff; font-size: 14px; font-weight: 700; line-height: 1.2; overflow-wrap: anywhere; }
.tb-aplats time { display: block; font-size: 13px; font-weight: 600; }
.tb-aplats__liste { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); padding: 0 12px; background: var(--pale); }
.tb-aplats__liste button { display: flex; align-items: center; gap: 8px; min-height: 44px; font-size: 16px; font-weight: 600; }
.tb-aplats__liste svg { flex: none; width: 26px; fill: none; stroke: currentColor; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round; }
.tb-aplats__liste path { stroke: var(--pale); stroke-width: 3.5; }
.tb-aplats__liste [aria-pressed=true] rect { fill: currentColor; }
.tb-aplats__liste [aria-pressed=true] span { text-decoration: line-through; }
```

```js
function initAplats(root = document) {
  root.querySelectorAll('.tb-aplats__liste button').forEach(b => b.addEventListener('click', () => b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true')));
}
```

**Pièges** : si deux zones voisines ont le même fond, ajouter un trait d'un pixel, pas une marge. Une couleur choisie par l'utilisateur peut être claire : calculer si le texte dessus doit être blanc ou foncé. Répéter le nom de la personne quelque part, car la couleur seule ne suffit pas à tout le monde. Sur téléphone, empiler les jours au lieu de rétrécir les colonnes.
