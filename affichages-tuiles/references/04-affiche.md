# 04. Affiche

**Essayer** : fais avancer la journée avec le curseur.

**Tags** : texte, tableau de bord

**Quand** : une information domine toutes les autres et se lit de loin : heure, compte à rebours, score, numéro appelé, prix.

**Reconnaître** : une page jaune, un chiffre qui touche presque les deux bords, un soleil orange derrière. Une bande bleu nuit en bas pour le reste. Trois couleurs franches, aucune ombre, aucun arrondi.

**Origine** : maquette 2 du panneau mural.

```html
<div class="tb tb-affiche">
  <section class="tu tb-affiche__haut">
    <p class="tu-texte">Samedi 26 décembre</p>
    <svg viewBox="0 0 400 168" role="img" aria-label="10:42"><path d="M20 164A180 150 0 0 1 380 164"/><circle r="52"/><text x="6" y="162" textLength="388" lengthAdjust="spacingAndGlyphs">10:42</text></svg>
  </section>
  <section class="tu tb-affiche__bas"><b class="tu-moyen">6°</b><p><span class="tb-affiche__petit">À 12:30</span><b class="tu-texte tu-coupe">Déjeuner chez Mamie</b></p></section>
  <div class="tb-affiche__curseur"><input type="range" min="523" max="1018" value="642" aria-label="Heure de la journée"></div>
</div>
```

```css
.tb-affiche { --page: #ffcb2e; --encre: #1c1650; --tuile: none; --vif: #ff7a2f; grid-template: minmax(0, 1fr) 72px 44px / minmax(0, 1fr); gap: 0; padding: 0; }
.tb-affiche .tu { border-radius: 0; }
.tb-affiche__haut { grid-template-rows: auto minmax(0, 1fr); align-content: stretch; padding-bottom: 0; }
.tb-affiche__haut > * { position: relative; }
.tb-affiche svg { width: 100%; height: 100%; overflow: visible; }
.tb-affiche path { fill: none; stroke: var(--encre); stroke-width: 2.5; stroke-dasharray: 1 8; stroke-linecap: round; }
.tb-affiche circle { fill: var(--vif); }
.tb-affiche text { fill: var(--encre); font: 900 168px Impact, "Roboto Condensed", "Arial Narrow", sans-serif; }
.tb-affiche__bas { grid-template-columns: auto minmax(0, 1fr); align-items: center; gap: 16px; background: var(--encre); color: #fff; }
.tb-affiche__bas .tu-moyen { color: var(--page); font-size: 48px; }
.tb-affiche__bas .tu-texte { font-size: 20px; font-weight: 700; letter-spacing: -.01em; }
.tb-affiche__petit { font-size: 14px; }
.tb-affiche__curseur { padding: 0 14px; background: var(--encre); }
.tb-affiche input { width: 100%; height: 100%; accent-color: var(--page); }
```

```js
// Place le soleil sur sa courbe : 0 au lever, 1 au coucher.
function placerSoleil(svg, part) {
  const angle = Math.PI * (1 - Math.min(1, Math.max(0, part)));
  svg.querySelector('circle').setAttribute('transform', `translate(${200 + 180 * Math.cos(angle)} ${164 - 150 * Math.sin(angle)})`);
}
function initAffiche(root = document) {
  root.querySelectorAll('.tb-affiche').forEach(p => {
    const curseur = p.querySelector('input'), svg = p.querySelector('svg');
    const poser = () => {
      const m = +curseur.value, heure = [Math.floor(m / 60), m % 60].map(n => String(n).padStart(2, '0')).join(':');
      svg.querySelector('text').textContent = heure; svg.setAttribute('aria-label', heure);
      curseur.setAttribute('aria-valuetext', heure); placerSoleil(svg, (m - curseur.min) / (curseur.max - curseur.min));
    };
    curseur.addEventListener('input', poser); poser();
  });
}
```

**Pièges** : `textLength` étire le chiffre à la largeur voulue quelle que soit la police : fournir une police étroite et grasse (Big Shoulders Display, par exemple), sinon les lettres se déforment. Le curseur sert à l'essai : dans la vraie page, l'heure le remplace. Une seule information géante par page. Ce style change la disposition : le dire avant de l'appliquer.
