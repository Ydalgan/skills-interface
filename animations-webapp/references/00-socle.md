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
