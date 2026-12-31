# 09. Hublot

**Essayer** : touche le ciel pour passer du jour à la nuit.

**Tags** : image, haut de page, verre

**Quand** : suivi d'un trajet, météo, suivi d'une livraison, réservation : un écran qui raconte un lieu ou un moment.

**Reconnaître** : une scène occupe tout l'écran, sans carte autour. Un seul chiffre très grand est posé directement dessus. Les détails flottent sur une plaque de verre en bas. L'ensemble change de lumière avec l'heure : bleu clair le jour, nuit violette avec un accent orangé.

**Origine** : une vidéo de refonte d'application de vol, en six demandes : hiérarchie, grille de 8, échelle de tailles (REGLE-20 et 21), image plein cadre, verre superposé, lumière ambiante. Scène et code originaux.

```html
<div class="tb tb-hublot" data-lumiere="jour">
  <button class="tb-hublot__scene" type="button" aria-label="Passer du jour à la nuit"><svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <circle class="sol" cx="200" cy="520" r="390"/><path class="terre" d="M-20 210c60-40 90-20 130-46 60-24 110 6 160-14 60-10 90 20 150 40v130H-20z"/><g class="villes"><circle cx="60" cy="196" r="2"/><circle cx="84" cy="188" r="1.5"/><circle cx="122" cy="176" r="2.4"/><circle cx="168" cy="172" r="1.6"/><circle cx="292" cy="168" r="2.4"/><circle cx="318" cy="176" r="1.5"/><circle cx="350" cy="190" r="2"/></g>
    <g transform="translate(20 -38)"><path class="route" d="M205 172Q262 122 318 142"/><circle class="but" cx="318" cy="142" r="5"/><path class="avion" d="M205 152l5 15 24 13v5l-24-6-2 13 7 6v3l-10-2-10 2v-3l7-6-2-13-24 6v-5l24-13z"/></g></svg></button>
  <section class="tb-hublot__vedette"><p>Lyon dans</p><b>2<small>h</small> 14<small>min</small></b></section>
  <section class="tb-hublot__verre"><p><b>NCE</b><i style="--part: 68%"></i><b>LYS</b></p><p><span>Vitesse<b>904 km/h</b></span><span>Altitude<b>11 900 m</b></span><span>Siège<b>24A</b></span></p></section>
</div>
```

```css
.tb-hublot { --haut: #6ea6df; --bas: #eaf4fc; --sol: #5f8f6b; --terre: #47775a; --encre: #0a1426; --verre: rgb(244 250 247 / .78); --accent: #0a1426; --bord: rgb(255 255 255 / .75); --route: #fff; position: relative; display: block; padding: 0; overflow: hidden; background: linear-gradient(var(--haut), var(--bas) 62%); transition: color .6s; }
.tb-hublot[data-lumiere=nuit] { --haut: #0a0d2e; --bas: #7b4a72; --sol: #171236; --terre: #221a45; --encre: #fff; --verre: rgb(20 17 48 / .72); --accent: #ffb163; --bord: rgb(255 255 255 / .2); --route: #ffd7a8; }
.tb-hublot__scene, .tb-hublot__scene svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.tb-hublot__scene * { transition: fill .6s, stroke .6s, opacity .6s; }
.tb-hublot .sol { fill: var(--sol); stroke: var(--bord); stroke-width: 3; } .tb-hublot .terre { fill: var(--terre); clip-path: circle(388px at 200px 520px); }
.tb-hublot .villes { fill: #ffc878; opacity: 0; } .tb-hublot[data-lumiere=nuit] .villes { opacity: 1; }
.tb-hublot .route { fill: none; stroke: var(--route); stroke-width: 2.5; stroke-dasharray: 5 6; } .tb-hublot .but { fill: var(--accent); stroke: #fff; stroke-width: 2.5; } .tb-hublot .avion { fill: #fff; stroke: #0a142640; }
.tb-hublot__vedette { position: absolute; top: 14px; left: 18px; pointer-events: none; font-size: 16px; }
.tb-hublot__vedette b { display: block; font-size: clamp(48px, 17cqw, 88px); font-weight: 600; line-height: 1; letter-spacing: -.045em; font-variant-numeric: tabular-nums; }
.tb-hublot__vedette small { margin-left: .05em; font-size: .42em; font-weight: 500; letter-spacing: 0; }
.tb-hublot__verre { position: absolute; inset: auto 12px 12px; display: grid; gap: 10px; max-width: 480px; padding: 12px 16px; border: 1px solid var(--bord); border-radius: 20px; background: var(--verre); -webkit-backdrop-filter: blur(14px) saturate(1.3); backdrop-filter: blur(14px) saturate(1.3); }
.tb-hublot__verre p { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.tb-hublot__verre p:first-child b { font-size: 22px; font-weight: 600; } .tb-hublot__verre span b { display: block; font-size: 15px; font-weight: 600; font-variant-numeric: tabular-nums; }
.tb-hublot__verre i { flex: 1; height: 4px; border-radius: 9px; background: linear-gradient(var(--accent), var(--accent)) 0 / var(--part) 100% no-repeat color-mix(in srgb, var(--encre) 22%, transparent); }
@media (prefers-reduced-motion: reduce) { .tb-hublot, .tb-hublot__scene * { transition: none; } }
```

```js
function initHublot(root = document) {
  root.querySelectorAll('.tb-hublot').forEach(p => p.querySelector('button').addEventListener('click', () => { p.dataset.lumiere = p.dataset.lumiere === 'jour' ? 'nuit' : 'jour'; }));
}
```

```css demo
.stage:has(.tb-hublot) { container-type: inline-size; }
```

**Pièges** : la lumière suit une vraie donnée (heure du lieu, météo), pas un bouton de décoration. Le chiffre se pose sur la partie calme de la scène. Avec une vraie photo, prévoir la version de nuit ou un voile. Le verre reste assez opaque pour lire dessous : au moins 70 %. Ce style change la disposition : le dire avant de l'appliquer.
