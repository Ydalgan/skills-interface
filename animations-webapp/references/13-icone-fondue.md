# 13. Icône qui se fond

**Essayer** : clique plusieurs fois sur l'icône.

**Tags** : icône, bouton

**Quand** : une icône en remplace une autre au même endroit : thème clair ou sombre, lecture et pause, menu et fermer, copier et coche.

**Mouvement mesuré** : l'ancienne icône rétrécit et se floute pendant que la nouvelle grandit et devient nette, les deux en même temps, en 0,15 à 0,2 s.

```html
<button class="fx-swap fx-focus" type="button" aria-pressed="false" aria-label="Thème sombre">
  <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg>
  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>
</button>
```

```css
.fx-swap { display: grid; place-items: center; width: 76px; height: 76px; border: 0; border-radius: 20px; background: #fff; color: #16181d; cursor: pointer; box-shadow: 0 6px 20px #0002; }
.fx-swap svg { grid-area: 1 / 1; width: 32px; height: 32px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; transition: opacity .18s, scale .2s var(--fx-out), filter .18s; }
.fx-swap[aria-pressed=false] svg:last-child, .fx-swap[aria-pressed=true] svg:first-child { opacity: 0; scale: .5; filter: blur(5px); }
@media (prefers-reduced-motion: reduce) { .fx-swap svg { transition: none; } }
```

```js
function initSwap(root = document) {
  root.querySelectorAll('.fx-swap').forEach(btn => btn.addEventListener('click', () => {
    const actif = btn.getAttribute('aria-pressed') !== 'true';
    btn.setAttribute('aria-pressed', actif);
    btn.dispatchEvent(new CustomEvent('fx:change', { bubbles: true, detail: { actif } }));
  }));
}
```

**Pièges** : garder le même libellé dans les deux états, puisque `aria-pressed` dit déjà s'il est actif. Si le sens du bouton change vraiment (Lecture, Pause), retirer `aria-pressed` et changer `aria-label`. Pas de flou animé sur de grandes surfaces : il coûte cher.
