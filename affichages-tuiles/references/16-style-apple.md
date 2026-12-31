# 16. Style Apple

**Essayer** : fais défiler le site, puis passe aux widgets.

**Tags** : tableau de bord, mise en page, verre

**Quand** : page d'accueil, présentation d'un produit ou d'une appli (version Site) ; tableau de bord personnel, maison, écran d'accueil (version Widgets).

**Reconnaître** : beaucoup de vide, une seule idée par tuile, un titre court en demi-gras, une phrase dessous, puis l'objet. Presque pas de couleur, sauf un bleu réservé à ce qui se clique. Aucune ombre ni bordure sur les tuiles. Côté iPhone : widgets très arrondis sur un fond d'écran, chiffres fins, commandes en verre clair.

**À dire à Claude** : « style Apple, comme apple.com », ou « widgets iOS avec Liquid Glass ». Pour un verre plus sombre et plus flou, voir AFFICHAGE-06 ; pour une vitre qui déforme vraiment le décor, AFFICHAGE-15.

**Mesuré sur apple.com** (27 décembre 2026) : fond de tuile `#f5f5f7`, texte `#1d1d1f`, 12 px de blanc entre les tuiles, coins droits. Titre 56 px en graisse 600, phrase 28 px en 400, exactement la moitié. Boutons en pilule de 44 px, un plein et un cerclé. Barre du haut de 44 px, translucide à 80 %, flou de 20 px. Une tuile noire coupe la série de grises.

**Origine** : la version Site suit ces mesures. La version Widgets est une interprétation du style de l'iPhone, sans mesure. Objets, textes et fond d'écran sont originaux.

```html
<div class="tb tb-apple" data-vue="site">
  <div class="tb-apple__site" tabindex="0" role="region" aria-label="Site">
    <nav aria-label="Produits"><b>Lune</b><button type="button" data-vers="0">Enceinte</button><button type="button" data-vers="1">Halo</button><button type="button" data-vers="2">Réveil</button></nav>
    <article><h2>Enceinte Lune</h2><p>Petite taille. Grande pièce.</p><div><button type="button">En savoir plus</button><button type="button">Acheter</button></div>
      <svg viewBox="0 0 240 200" aria-hidden="true"><defs><linearGradient id="ap-corps"><stop offset="0" stop-color="#8f949c"/><stop offset=".3" stop-color="#f4f5f7"/><stop offset=".62" stop-color="#d3d6db"/><stop offset="1" stop-color="#777c85"/></linearGradient><pattern id="ap-maille" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0h6M0 0v6" stroke="#4b5058" stroke-opacity=".3" stroke-width="1.4"/></pattern><radialGradient id="ap-ombre"><stop offset="0" stop-opacity=".35"/><stop offset="1" stop-opacity="0"/></radialGradient></defs><ellipse cx="120" cy="184" rx="96" ry="13" fill="url(#ap-ombre)"/><rect x="52" y="10" width="136" height="174" rx="56" fill="url(#ap-corps)"/><rect x="52" y="10" width="136" height="174" rx="56" fill="url(#ap-maille)"/><ellipse cx="120" cy="30" rx="44" ry="11" fill="#1d1d1f"/><ellipse cx="120" cy="29" rx="20" ry="4" fill="#7db7ff"/></svg></article>
    <article class="est-noire"><h2>Halo</h2><p>La lumière, sans la lampe.</p><div><button type="button">En savoir plus</button><button type="button">Acheter</button></div>
      <svg viewBox="0 0 240 200" aria-hidden="true"><defs><linearGradient id="ap-halo" x2="1" y2="1"><stop offset="0" stop-color="#ffe2ad"/><stop offset=".5" stop-color="#ff9d5c"/><stop offset="1" stop-color="#c65bd8"/></linearGradient><filter id="ap-flou" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="13"/></filter></defs><circle cx="120" cy="100" r="68" fill="none" stroke="url(#ap-halo)" stroke-width="16" filter="url(#ap-flou)"/><circle cx="120" cy="100" r="68" fill="none" stroke="url(#ap-halo)" stroke-width="9"/></svg></article>
    <article><h2>Réveil Aube</h2><p>Le jour se lève avec toi.</p><div><button type="button">En savoir plus</button><button type="button">Acheter</button></div>
      <svg viewBox="0 0 240 200" aria-hidden="true"><defs><linearGradient id="ap-aube" x2="0" y2="1"><stop offset="0" stop-color="#ffd58a"/><stop offset="1" stop-color="#f0785a"/></linearGradient></defs><ellipse cx="120" cy="184" rx="90" ry="12" fill="url(#ap-ombre)"/><circle cx="120" cy="98" r="86" fill="#fff"/><circle cx="120" cy="98" r="76" fill="url(#ap-aube)"/><path d="M120 98V48M120 98l32 20" stroke="#1d1d1f" stroke-width="7" stroke-linecap="round"/></svg></article>
  </div>
  <div class="tb-apple__widgets" hidden>
    <section class="tu tu-ciel"><p>Paris</p><b class="tb-apple__fin">6°</b><p class="tu-coupe">Éclaircies</p></section>
    <section class="tu tu-date"><p>samedi</p><b class="tb-apple__fin">26</b><p class="tu-coupe">12:30 Déjeuner</p></section>
    <section class="tu tu-anneaux"><svg viewBox="0 0 64 64" role="img" aria-label="Bouger 84 %, marcher 60 %"><g fill="none" stroke-width="8" stroke-linecap="round" transform="rotate(-90 32 32)"><circle cx="32" cy="32" r="27" stroke="#4a1020"/><circle cx="32" cy="32" r="27" stroke="#ff3b62" pathLength="100" stroke-dasharray="84 100"/><circle cx="32" cy="32" r="17" stroke="#26400a"/><circle cx="32" cy="32" r="17" stroke="#a6f02c" pathLength="100" stroke-dasharray="60 100"/></g></svg><p><span>Bouger</span><b>84 %</b><span>Marche</span><b>60 %</b></p></section>
    <section class="tu tu-liquide"><p>Salon</p><b class="tb-apple__fin">21°</b><p class="tu-coupe">2 lampes</p></section>
  </div>
  <div class="tb-apple__choix tu-liquide" role="group" aria-label="Version"><button type="button" data-choix="site" aria-pressed="true">Site</button><button type="button" data-choix="widgets" aria-pressed="false">Widgets</button></div>
</div>
```

```css
.tb-apple { --page: #fff; --tuile: #f5f5f7; --encre: #1d1d1f; --lien: #0066cc; --bouton: #0071e3; --rayon: 24px; position: relative; display: block; padding: 0; overflow: hidden; container-type: inline-size; font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", Inter, "Helvetica Neue", Arial, sans-serif; }
.tb-apple [hidden] { display: none; }
/* Le site */
.tb-apple__site { position: absolute; inset: 0; display: grid; align-content: start; gap: 12px; overflow-y: auto; }
.tb-apple nav { position: sticky; top: 0; z-index: 1; display: flex; justify-content: center; align-items: center; gap: clamp(4px, 3cqw, 28px); height: 44px; margin-bottom: -12px; background: rgb(245 245 247 / .8); -webkit-backdrop-filter: saturate(1.8) blur(20px); backdrop-filter: saturate(1.8) blur(20px); }
.tb-apple nav b { font-size: 15px; font-weight: 600; } .tb-apple nav button { min-width: 44px; min-height: 44px; padding: 0 8px; font-size: 12px; text-align: center; }
.tb-apple article { display: grid; justify-items: center; padding: clamp(24px, 5cqw, 56px) 16px 28px; background: var(--tuile); text-align: center; scroll-margin-top: 44px; }
.tb-apple article.est-noire { --lien: #2997ff; background: #000; color: #f5f5f7; }
.tb-apple h2 { --titre: clamp(32px, 5cqw, 56px); font-size: var(--titre); font-weight: 600; line-height: 1.07; letter-spacing: -.005em; }
.tb-apple article p { margin-top: 6px; font-size: clamp(19px, 2.5cqw, 28px); line-height: 1.15; }
.tb-apple article div { display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin: 14px 0 20px; }
.tb-apple article button { min-height: 44px; padding: 0 20px; border: 1px solid var(--lien); border-radius: 99px; color: var(--lien); font-size: 17px; letter-spacing: -.022em; }
.tb-apple article button:first-child { border-color: var(--bouton); background: var(--bouton); color: #fff; } .tb-apple article button:focus-visible { outline: 3px solid var(--lien); outline-offset: 3px; }
.tb-apple article svg { width: min(240px, 74%); }
/* Les widgets */
.tb-apple__widgets { position: absolute; inset: 0; display: grid; grid-template: repeat(2, minmax(0, 1fr)) / repeat(2, minmax(0, 1fr)); gap: 12px; padding: 12px 12px 66px; background: radial-gradient(circle at 88% 96%, #7a3f8f, transparent 48%), radial-gradient(circle at 8% 100%, #b04a3c, transparent 46%), linear-gradient(165deg, #12386e, #2a5f94 55%, #34457f); }
.tb-apple .tu { gap: 1px; color: #fff; font-size: clamp(14px, 12cqh, 20px); font-weight: 500; }
@supports (corner-shape: squircle) { .tb-apple .tu { border-radius: 36px; corner-shape: squircle; } }
.tb-apple__fin { display: block; font-size: clamp(34px, 38cqh, 84px); font-weight: 300; line-height: 1; letter-spacing: -.03em; font-variant-numeric: tabular-nums; }
.tb-apple .tu p { font-size: clamp(14px, 14cqh, 20px); }
.tb-apple .tu-ciel { background: linear-gradient(#1f5c9e, #3373ab); }
.tb-apple .tu-date { background: #fff; color: #1d1d1f; } .tu-date p:first-child { color: #d70015; font-weight: 600; text-transform: uppercase; }
.tb-apple .tu-anneaux { grid-template-columns: auto auto; justify-content: center; align-items: center; gap: 12px; background: #000; } .tu-anneaux svg { width: min(66cqh, 44cqw); } .tu-anneaux :is(b, span) { display: block; font-size: clamp(12px, 12cqh, 18px); line-height: 1.25; } .tu-anneaux b:nth-of-type(1) { color: #ff6b88; } .tu-anneaux b:nth-of-type(2) { color: #a6f02c; }
/* Liquid Glass : peu de flou, un voile léger, la lumière prise dans le bord */
.tb-apple .tu-liquide { background: rgb(255 255 255 / .08); -webkit-backdrop-filter: blur(6px) saturate(1.7); backdrop-filter: blur(6px) saturate(1.7); box-shadow: inset 1.5px 1.5px 1px -.5px rgb(255 255 255 / .75), inset -1.5px -1.5px 1px -.5px rgb(255 255 255 / .5), inset 0 0 14px rgb(255 255 255 / .16), 0 6px 20px rgb(0 0 0 / .16); }
.tb-apple .tb-apple__choix { position: absolute; bottom: 8px; left: 50%; z-index: 2; display: grid; grid-template-columns: 1fr 1fr; padding: 3px; border-radius: 99px; background: rgb(255 255 255 / .62); translate: -50% 0; }
.tb-apple__choix::before { content: ""; position: absolute; inset: 3px 50% 3px 3px; border-radius: 99px; background: rgb(255 255 255 / .8); box-shadow: 0 1px 5px rgb(0 0 0 / .18); transition: translate .35s cubic-bezier(.3, 1.3, .5, 1); }
.tb-apple[data-vue=widgets] .tb-apple__choix::before { translate: 100% 0; }
.tb-apple__choix button { position: relative; min-width: 88px; min-height: 44px; border-radius: 99px; color: #1d1d1f; font-size: 15px; font-weight: 600; text-align: center; }
@media (prefers-reduced-transparency: reduce) { .tb-apple nav, .tb-apple .tb-apple__choix { background: #f5f5f7; } .tb-apple .tu.tu-liquide { background: #2b4a78; } }
@media (prefers-reduced-motion: reduce) { .tb-apple__choix::before { transition: none; } }
```

```css demo
@media (max-height: 400px) { .tb-apple article { padding-top: 14px; } .tb-apple article p { margin-top: 2px; } .tb-apple article div { margin: 10px 0 8px; } } /* l'aperçu est bas : on resserre pour voir l'objet */
```

```js
function initApple(root = document) {
  root.querySelectorAll('.tb-apple').forEach(p => {
    const site = p.querySelector('.tb-apple__site'), widgets = p.querySelector('.tb-apple__widgets'), tuiles = site.querySelectorAll('article');
    const doux = () => matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
    p.querySelectorAll('[data-vers]').forEach(b => b.addEventListener('click', () => site.scrollTo({ top: tuiles[b.dataset.vers].offsetTop - 44, behavior: doux() })));
    p.querySelectorAll('[data-choix]').forEach(b => b.addEventListener('click', () => {
      p.dataset.vue = b.dataset.choix; site.hidden = b.dataset.choix !== 'site'; widgets.hidden = !site.hidden;
      p.querySelectorAll('[data-choix]').forEach(x => x.setAttribute('aria-pressed', x === b));
    }));
  });
}
```

**Pièges** : tout repose sur la photo : sans une belle image détourée, la page paraît vide. Une phrase par tuile, pas trois. Ne jamais reprendre le logo, les photos ni les noms de produits d'Apple. La police San Francisco n'est autorisée que sur les appareils Apple : ne pas l'héberger, `-apple-system` la prend quand elle est là, sinon Inter. Le verre est réservé aux commandes posées au-dessus du contenu ; pour un texte important, augmenter le voile.
