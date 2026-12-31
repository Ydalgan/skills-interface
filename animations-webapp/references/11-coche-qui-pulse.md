# 11. Coche qui se dessine

**Essayer** : clique sur le bouton et regarde la coche.

**Tags** : confirmation, icône

**Quand** : confirmer un enregistrement ou un envoi court, sans ouvrir de message. Si l'attente dépasse une seconde, préférer ANIM-17 ; si l'avancement est connu, ANIM-06.

**Mouvement mesuré** : le fond passe au vert en 0,1 s, la coche se trace en 0,15 s environ, le bouton gonfle de 5 % puis revient, un anneau s'écarte et s'efface. Le tout tient en une demi-seconde.

```html
<button class="fx-done fx-focus" type="button">
  <span class="fx-done__avant">Enregistrer</span>
  <span class="fx-done__apres" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18"><path d="M5 13l4.5 4.5L19 7.5" pathLength="1"/></svg>Enregistré</span>
</button>
```

```css
.fx-done { position: relative; display: grid; place-items: center; padding: 15px 30px; border: 0; border-radius: 12px; background: var(--fx-ink); color: #fff; font: inherit; font-weight: 600; cursor: pointer; transition: background .12s; }
.fx-done > span { grid-area: 1 / 1; display: flex; align-items: center; gap: 8px; transition: opacity .12s, translate .2s var(--fx-out); }
.fx-done__apres { opacity: 0; translate: 0 6px; }
.fx-done path { fill: none; stroke: currentColor; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 1; stroke-dashoffset: 1; }
.fx-done::after { content: ""; position: absolute; inset: 0; border: 2px solid var(--fx-success); border-radius: inherit; opacity: 0; pointer-events: none; }
.fx-done[aria-busy=true] { opacity: .75; }
.fx-done.is-done { background: #007a45; animation: fx-done-pouls .35s .08s ease-out; }
.fx-done.is-done .fx-done__avant { opacity: 0; translate: 0 -6px; }
.fx-done.is-done .fx-done__apres { opacity: 1; translate: 0; }
.fx-done.is-done path { stroke-dashoffset: 0; transition: stroke-dashoffset .18s .1s ease-out; }
.fx-done.is-done::after { animation: fx-done-anneau .45s .15s ease-out; }
@keyframes fx-done-pouls { 40% { scale: 1.05; } }
@keyframes fx-done-anneau { from { opacity: .7; } to { opacity: 0; inset: -10px; border-radius: 20px; } }
@media (prefers-reduced-motion: reduce) { .fx-done, .fx-done::after, .fx-done * { animation: none !important; transition: none !important; } }
```

```js
function initDone(root = document, retour = 1800) {
  root.querySelectorAll('.fx-done').forEach(btn => {
    const live = fxLive(btn);
    let occupe = false;
    btn.addEventListener('click', async () => {
      if (occupe) return;
      occupe = true; live.textContent = '';
      btn.setAttribute('aria-busy', 'true');
      try {
        await fxAction(btn);
        btn.classList.add('is-done');
        live.textContent = btn.querySelector('.fx-done__apres').textContent;
        setTimeout(() => { btn.classList.remove('is-done'); occupe = false; }, retour);
      } catch (e) { live.textContent = e.message || 'Échec, réessaie.'; occupe = false; }
      btn.removeAttribute('aria-busy');
    });
  });
}
```

**Pièges** : la coche n'apparaît qu'après la réponse du serveur : passer la requête à `e.detail.waitUntil()` dans l'événement `fx:action`. En cas d'échec, afficher aussi le message à l'écran.
