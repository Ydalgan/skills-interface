# 17. Bouton qui se resserre

**Essayer** : clique sur « Réserver ».

**Tags** : bouton, chargement

**Quand** : action dont la durée est inconnue, d'une à quelques secondes : réserver, payer, envoyer. Si le pourcentage est connu, préférer ANIM-06 ; si la réponse est quasi immédiate, ANIM-11.

**Mouvement mesuré** : le libellé s'efface, le bouton se resserre en rond en 0,2 s, l'arc tourne et s'allonge, puis le rond devient vert avec une coche et le résultat s'écrit dessous.

```html
<div class="fx-load">
  <button class="fx-load__btn fx-focus" type="button"><span>Réserver à 20 h 30</span>
    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8" pathLength="1"/><path d="M6 12.5l4 4L18 8.5" pathLength="1"/></svg></button>
  <p role="status" data-done="Table réservée, 20 h 30"></p>
</div>
```

```css
.fx-load { display: grid; justify-items: center; gap: 12px; width: min(280px, 100%); }
.fx-load p { min-height: 1.4em; margin: 0; font-weight: 600; }
.fx-load__btn { position: relative; display: grid; grid-template-columns: 100%; place-items: center; width: 100%; height: 56px; padding: 0; overflow: hidden; border: 0; border-radius: 28px; background: var(--fx-ink); color: #fff; font: inherit; font-weight: 600; white-space: nowrap; cursor: pointer; transition: width .28s var(--fx-out), background .15s; }
.fx-load__btn > * { grid-area: 1 / 1; transition: opacity .12s; }
.fx-load svg { width: 30px; height: 30px; fill: none; stroke: currentColor; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round; opacity: 0; }
.fx-load circle { stroke-dasharray: .25 1; transform-origin: center; }
.fx-load path { stroke-dasharray: 1; stroke-dashoffset: 1; opacity: 0; }
.fx-load[data-state=busy] .fx-load__btn, .fx-load[data-state=done] .fx-load__btn { width: 56px; cursor: default; }
.fx-load:is([data-state=busy], [data-state=done]) span { opacity: 0; }
.fx-load:is([data-state=busy], [data-state=done]) svg { opacity: 1; transition-delay: .15s; }
.fx-load[data-state=busy] circle { animation: fx-load-tour .8s linear infinite, fx-load-arc 1.6s ease-in-out infinite alternate; }
.fx-load[data-state=done] .fx-load__btn { background: #12833f; animation: fx-load-pop .35s ease-out; }
.fx-load[data-state=done] circle { opacity: 0; }
.fx-load[data-state=done] path { opacity: 1; stroke-dashoffset: 0; transition: stroke-dashoffset .2s ease-out; }
@keyframes fx-load-tour { to { rotate: 360deg; } }
@keyframes fx-load-arc { to { stroke-dasharray: .75 1; } }
@keyframes fx-load-pop { 45% { scale: 1.12; } }
@media (prefers-reduced-motion: reduce) { .fx-load__btn, .fx-load__btn * { transition: none !important; } .fx-load[data-state=done] .fx-load__btn { animation: none; } .fx-load[data-state=busy] circle { animation-duration: 2.5s, 0s; } }
```

```js
function initLoad(root = document) {
  root.querySelectorAll('.fx-load').forEach(el => {
    const btn = el.querySelector('button'), msg = el.querySelector('[role=status]');
    btn.addEventListener('click', async () => {
      if (el.dataset.state === 'busy' || el.dataset.state === 'done') return;
      el.dataset.state = 'busy'; msg.textContent = '';
      btn.setAttribute('aria-disabled', 'true');
      try { await fxAction(el); el.dataset.state = 'done'; msg.textContent = msg.dataset.done; }
      catch (e) { el.dataset.state = 'idle'; msg.textContent = e.message || 'Échec, réessaie.'; btn.removeAttribute('aria-disabled'); }
    });
    el.fxReset = () => { el.dataset.state = 'idle'; msg.textContent = ''; btn.removeAttribute('aria-disabled'); };
  });
}
```

```js demo
document.querySelector('.fx-load').addEventListener('fx:action', e => { const el = e.currentTarget; e.detail.waitUntil(new Promise(r => setTimeout(r, 1500))); setTimeout(el.fxReset, 4200); });
```

**Pièges** : garder `grid-template-columns: 100%`, sinon le libellé, plus large que le rond, décale l'arc et la coche. Le bouton ne repart pas tout seul : un second envoi est bloqué tant que la réponse n'est pas arrivée. Prévoir un délai maximal côté requête, sinon l'arc tourne sans fin.
