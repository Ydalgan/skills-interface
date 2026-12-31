# 00. Socle commun

À inclure une seule fois par application, avant toute fiche. Remplacer les couleurs par les variables existantes du projet (`--fx-ink: var(--color-primary)`), pas l'inverse.

```css
:root {
  --fx-ink: #0d0d0d;          /* surface forte */
  --fx-paper: #eceeeb;        /* surface claire, texte sur ink */
  --fx-track: #2f2817;        /* piste, squelette */
  --fx-muted: #a3a3a3;        /* placeholder sur ink */
  --fx-danger-bg: #240c0c;
  --fx-danger: #ff7f80;
  --fx-success: #00b862;
  --fx-like: #e60012;
  --fx-focus: #2f6fed;
  /* Ressorts pré-calculés : dépassement d'environ 5 % et 13 % */
  --fx-spring-soft: linear(0, 0.036, 0.124, 0.243, 0.374, 0.504, 0.625, 0.731, 0.821, 0.894, 0.95, 0.991, 1.019, 1.037, 1.047, 1.05, 1.049, 1.045, 1.039, 1.033, 1.026, 1.02, 1.014, 1.01, 1.006, 1.003, 1.001, 0.999, 1);
  --fx-spring: linear(0, 0.057, 0.196, 0.376, 0.564, 0.738, 0.883, 0.993, 1.068, 1.111, 1.129, 1.127, 1.112, 1.09, 1.065, 1.042, 1.021, 1.005, 0.994, 0.987, 0.984, 0.983, 0.985, 0.987, 0.99, 0.994, 0.996, 0.999, 1);
  --fx-out: cubic-bezier(.22, 1, .36, 1);
}
html { -webkit-tap-highlight-color: transparent; } /* pas d'éclair bleu au toucher sur téléphone */
.fx-focus:focus-visible { outline: 3px solid var(--fx-focus); outline-offset: 3px; }
/* Base des icônes animées (ANIM-84 à 93) : --fond doit être la couleur derrière l'icône */
.ic { --accent: #ff6a1a; --fond: #fff; display: grid; place-items: center; width: 132px; height: 132px; padding: 0; border: 0; border-radius: 28px; background: var(--fond); color: #17171a; cursor: pointer; }
.ic svg { width: 66%; overflow: visible; fill: none; stroke: currentColor; stroke-width: 2.8; stroke-linecap: round; stroke-linejoin: round; } .ic .plein { fill: var(--fond); }
.ic:focus-visible, .gr button:focus-visible { outline: 3px solid var(--fx-focus); outline-offset: 3px; }
/* Base des graphiques (ANIM-94 à 105) : une carte unie, un titre, une valeur, un bouton pour la période suivante */
.gr { --encre: #141a40; position: relative; display: flex; flex-direction: column; width: min(288px, 100%); height: 256px; margin: 0; padding: 16px; border-radius: 20px; background: var(--fond); color: var(--encre); font-size: 14px; line-height: 1.2; }
.gr figcaption { font-weight: 600; } .gr figcaption b { display: block; min-height: 30px; margin-top: 3px; font-size: 24px; font-variant-numeric: tabular-nums; }
.gr svg { display: block; width: 100%; margin-top: auto; } .gr text { fill: currentColor; font-family: inherit; }
.gr__suite { position: absolute; z-index: 1; top: 2px; right: 4px; min-height: 44px; padding: 0 12px; border: 0; background: none; color: inherit; font: inherit; font-weight: 600; cursor: pointer; }
/* Base des chargements illustrés (ANIM-64 à 83) : dessin, puis texte facultatif */
.ch { display: grid; justify-items: center; text-align: center; max-width: 100%; } .ch p { margin: 0; font-weight: 600; } .ch svg { max-width: 100%; }
/* Base des interrupteurs illustrés (ANIM-49 à 63) */
.it { --on: #1d2b05; --it-doux: cubic-bezier(.5, 0, .2, 1); --it-ressort: linear(0, .06, .21, .4, .6, .77, .9, .99, 1.05, 1.07, 1.06, 1.04, 1.02, 1, .99, 1); position: relative; flex: none; width: 176px; height: 81px; padding: 0; border: 0; border-radius: 99px; background: none; cursor: pointer; }
.it > svg { display: block; width: 100%; height: 100%; overflow: visible; }
.it__piste { fill: #cfccc4; transition: fill .3s; } .it[aria-checked="true"] .it__piste { fill: var(--on); }
.it__bouton { transition: translate .45s var(--it-doux); } .it[aria-checked="true"] .it__bouton { translate: 86px; }
.it:focus-visible { outline: 3px solid var(--fx-focus); outline-offset: 5px; }
@media (prefers-reduced-motion: reduce) { .it, .it *, .it *::after { transition: none !important; animation: none !important; } }
.fx-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
```

```js
const fxReduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const fxFinePointer = () => matchMedia('(hover: hover) and (pointer: fine)').matches;
const fxMs = ms => (fxReduced() ? 0 : ms);
const fxClamp = (v, min = 0, max = 1) => Math.min(max, Math.max(min, v));
// Zone annoncée par les lecteurs d'écran, posée juste après l'élément.
function fxLive(el) {
  const live = Object.assign(document.createElement('span'), { className: 'fx-sr' });
  live.setAttribute('role', 'status');
  el.after(live);
  return live;
}
// Émet fx:action et attend la promesse que l'application donne avec e.detail.waitUntil(promesse).
async function fxAction(el, detail = {}) {
  let attente;
  el.dispatchEvent(new CustomEvent('fx:action', { bubbles: true, detail: { ...detail, waitUntil: p => { attente = p; } } }));
  return attente;
}
// Boucle d'animation suspendue dès que l'élément sort de l'écran. tick reçoit les secondes écoulées.
function fxLoop(el, tick) {
  let raf = 0, avant = 0;
  const run = t => { const dt = Math.min(t - (avant || t), 50) / 1000; avant = t; raf = requestAnimationFrame(run); tick(dt, t); };
  new IntersectionObserver(es => { cancelAnimationFrame(raf); avant = 0; if (es.at(-1).isIntersecting) raf = requestAnimationFrame(run); }).observe(el);
}
// Fait glisser une liste de nombres vers de nouvelles valeurs, depuis là où elle en est. dessin reçoit la liste à chaque image.
function fxVers(el, vers, ms, dessin) {
  const de = el.fxVu ?? vers, debut = performance.now(), duree = fxMs(ms);
  cancelAnimationFrame(el.fxRaf);
  const pas = t => {
    const k = duree ? fxClamp((t - debut) / duree) : 1, e = k < .5 ? 4 * k ** 3 : 1 - (2 - 2 * k) ** 3 / 2;
    el.fxVu = vers.map((v, i) => de[i] + (v - de[i]) * e);
    dessin(el.fxVu);
    if (k < 1) el.fxRaf = requestAnimationFrame(pas);
  };
  pas(debut);
}
// Icônes animées : joue la scène une fois, et bascule aria-pressed s'il existe.
document.addEventListener('click', async e => {
  const b = e.target.closest('.ic');
  if (!b) return;
  if (b.hasAttribute('aria-pressed')) b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true');
  if (fxReduced()) return;
  b.removeAttribute('data-joue'); b.getBoundingClientRect(); b.dataset.joue = '';
  try { await Promise.all(b.getAnimations({ subtree: true }).map(a => a.finished)); b.removeAttribute('data-joue'); } catch { /* relancée entre-temps */ }
});
// Interrupteurs illustrés : bascule l'état, émet fx:change, et pose data-joue (on ou off) le temps de la scène.
document.addEventListener('click', e => {
  const b = e.target.closest('.it');
  if (!b) return;
  const on = b.getAttribute('aria-checked') !== 'true';
  b.setAttribute('aria-checked', on);
  if (!fxReduced()) { b.removeAttribute('data-joue'); b.getBoundingClientRect(); b.dataset.joue = on ? 'on' : 'off'; } // relance l'animation même en plein milieu
  b.dispatchEvent(new CustomEvent('fx:change', { bubbles: true, detail: { on } }));
});
// Avancement de 0 à 1 d'une piste haute, dans la page ou dans un conteneur qui défile.
function fxScroll(piste, cb) {
  let sc = piste.parentElement;
  while (sc && sc !== document.body && !/auto|scroll/.test(getComputedStyle(sc).overflowY)) sc = sc.parentElement;
  const page = !sc || sc === document.body;
  const run = () => {
    const r = piste.getBoundingClientRect(), haut = page ? 0 : sc.getBoundingClientRect().top, h = page ? innerHeight : sc.clientHeight;
    cb(fxClamp((haut - r.top) / Math.max(1, r.height - h)));
  };
  (page ? window : sc).addEventListener('scroll', run, { passive: true });
  new ResizeObserver(run).observe(piste);
  run();
}
```

```css demo
.fx-view { width: min(360px, 100%); height: 250px; overflow-y: auto; border-radius: 16px; background: #fff; color: #111; scrollbar-width: thin; }
```

`linear()` et `@property` demandent un navigateur de 2024 ou plus récent. Sans eux, l'état final reste correct, seul le mouvement disparaît.
