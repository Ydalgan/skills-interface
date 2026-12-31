# 05. Chargement qui passe le relais

**Essayer** : clique sur « Rejouer ».

**Tags** : chargement, carte

**Quand** : contenu dont la mise en page est connue avant les données (fiche, carte, tête de page). Sous 200 ms de chargement, ne pas afficher de squelette du tout.

**Mouvement mesuré** : une onde traverse le squelette de gauche à droite, image puis textes. La dernière onde révèle le vrai contenu sur son passage, au lieu d'un fondu ou d'un saut.

**Écart volontaire** : la vidéo attend la fin d'un cycle. Ici l'onde en cours est accélérée dès que les données arrivent, pour ne pas faire attendre l'utilisateur.

**À dire à Claude** : « skeleton loader ». Pour un simple fondu, plus discret, voir ANIM-48.

```html
<article class="fx-relay" aria-busy="true">
  <div class="fx-relay__content" inert>
    <div class="demo-photo" role="img" aria-label="Photo de la collection"></div>
    <div class="demo-text"><h3>Nouvelle collection</h3><p>Douze pièces, cousues à la main.</p><button type="button">Voir</button></div>
  </div>
  <div class="fx-relay__skeleton" aria-hidden="true">
    <i style="width:110px;height:150px"></i>
    <div><i style="width:120px;height:18px"></i><i style="width:92px;height:18px"></i><i style="width:140px;height:10px"></i><i style="width:80px;height:34px;border-radius:99px;margin-top:auto"></i></div>
  </div>
</article>
```

```css
@property --fx-wave { syntax: '<percentage>'; inherits: false; initial-value: -25%; }
.fx-relay { display: grid; }
.fx-relay > * { grid-area: 1 / 1; display: flex; gap: 16px; }
.fx-relay__skeleton > div { display: flex; flex-direction: column; gap: 9px; }
.fx-relay__skeleton i { display: block; border-radius: 8px; background: var(--fx-track); }
.fx-relay__skeleton { mask-image: linear-gradient(90deg, #000 calc(var(--fx-wave) - 22%), rgb(0 0 0 / .35) var(--fx-wave), #000 calc(var(--fx-wave) + 22%)); animation: fx-wave 1.2s linear infinite; }
.fx-relay__content { visibility: hidden; }
.fx-relay.is-revealing .fx-relay__content { visibility: visible; mask-image: linear-gradient(90deg, #000 calc(var(--fx-wave) - 22%), transparent var(--fx-wave)); animation: fx-wave .6s ease-in-out both; }
.fx-relay.is-revealing .fx-relay__skeleton { mask-image: linear-gradient(90deg, transparent calc(var(--fx-wave) - 22%), #000 var(--fx-wave)); animation: fx-wave .6s ease-in-out both; }
.fx-relay.is-ready .fx-relay__content { visibility: visible; }
.fx-relay.is-ready .fx-relay__skeleton { display: none; }
@keyframes fx-wave { from { --fx-wave: -25%; } to { --fx-wave: 125%; } }
@media (prefers-reduced-motion: reduce) { .fx-relay__skeleton { animation: none; } }
```

```js
// À appeler quand les données sont écrites dans .fx-relay__content
async function relayReveal(el) {
  if (el.dataset.relay) return;
  el.dataset.relay = 'pending';
  await Promise.all([...el.querySelectorAll('.fx-relay__content img')].map(i => i.decode().catch(() => {})));
  if (!fxReduced()) {
    const skeleton = el.querySelector('.fx-relay__skeleton');
    const wave = skeleton.getAnimations()[0];
    if (wave) {
      wave.updatePlaybackRate(3);
      await Promise.race([
        new Promise(r => skeleton.addEventListener('animationiteration', r, { once: true })),
        new Promise(r => setTimeout(r, 450)), // onglet en arrière-plan : ne jamais bloquer le contenu
      ]);
    }
    el.classList.add('is-revealing');
    await new Promise(r => setTimeout(r, 620));
  }
  el.classList.add('is-ready');
  el.classList.remove('is-revealing');
  el.removeAttribute('aria-busy');
  el.querySelector('.fx-relay__content').inert = false;
}
```

```css demo
.demo-photo { width: 110px; height: 150px; border-radius: 8px; background: linear-gradient(160deg, #8fc3dc, #56703f 60%, #b5793a); }
.demo-text { display: flex; flex-direction: column; align-items: flex-start; width: 150px; }
.demo-text h3 { margin: 0; font-size: 18px; } .demo-text p { margin: 8px 0; font-size: 13px; }
.demo-text button { margin-top: auto; padding: 8px 24px; border: 0; border-radius: 99px; background: var(--fx-ink); color: #fff; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-relay');
  const run = () => {
    el.classList.remove('is-ready'); delete el.dataset.relay;
    el.setAttribute('aria-busy', 'true'); el.querySelector('.fx-relay__content').inert = true;
    setTimeout(() => relayReveal(el), 2200);
  };
  const again = Object.assign(document.createElement('button'), { textContent: 'Rejouer', className: 'replay' });
  again.onclick = run; el.after(again); run();
})();
```

**Pièges** : le squelette doit avoir les dimensions du contenu final, sinon la page saute. En cas d'erreur de chargement, remplacer le squelette par un message et un bouton « Réessayer » ; ne jamais laisser l'onde tourner sans fin.
