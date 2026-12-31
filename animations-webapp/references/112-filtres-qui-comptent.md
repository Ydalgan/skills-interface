# 112. Filtres qui comptent

**Essayer** : touche plusieurs filtres.

**Tags** : liste, bouton

**Quand** : recherche, catalogue, liste filtrable.

**À dire à Claude** : « filters », la pastille se remplit avec une coche et le bouton annonce le nombre de résultats.

**Mouvement mesuré** : la coche pousse le texte en 0,2 s, la pastille se remplit, et le nombre du bouton défile jusqu'au nouveau total.

```html
<div class="mi-filtres"><div role="group" aria-label="Filtres"><button type="button" aria-pressed="false">Pizza</button><button type="button" aria-pressed="false">Sushi</button><button type="button" aria-pressed="false">Végétarien</button><button type="button" aria-pressed="false">Tacos</button><button type="button" aria-pressed="false">Ouvert</button><button type="button" aria-pressed="false">Tout près</button></div><button class="mi-filtres__voir" type="button"></button></div>
```

```css
.mi-filtres { display: grid; justify-items: center; gap: 18px; width: min(288px, 100%); } .mi-filtres div { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
.mi-filtres button { min-height: 44px; padding: 0 15px; border: 0; border-radius: 99px; background: #fff; color: #1f3305; font: inherit; font-weight: 600; cursor: pointer; transition: background .2s, color .2s, scale .15s; } .mi-filtres button:active { scale: .95; } .mi-filtres button:focus-visible { outline: 3px solid #1f3305; outline-offset: 2px; }
.mi-filtres [aria-pressed]::before { content: "✓"; display: inline-block; width: 0; overflow: hidden; opacity: 0; vertical-align: bottom; transition: width .2s var(--fx-out), opacity .2s; } .mi-filtres [aria-pressed=true] { background: #3c6b06; color: #fff; } .mi-filtres [aria-pressed=true]::before { width: 1.25em; opacity: 1; }
.mi-filtres__voir.mi-filtres__voir { min-width: 190px; background: #1f3305; color: #fff; font-variant-numeric: tabular-nums; } .mi-filtres__voir:disabled { opacity: .75; cursor: default; }
@media (prefers-reduced-motion: reduce) { .mi-filtres *, .mi-filtres *::before { transition: none !important; } }
```

```js
// el.compter(filtresActifs) rend le nombre de résultats : à fournir par l'application.
function initFiltres(root = document) {
  root.querySelectorAll('.mi-filtres').forEach(el => {
    const voir = el.querySelector('.mi-filtres__voir'), filtres = [...el.querySelectorAll('[aria-pressed]')];
    const montrer = ms => {
      const n = el.compter?.(filtres.filter(f => f.getAttribute('aria-pressed') === 'true').map(f => f.textContent)) ?? 0;
      voir.disabled = !n;
      fxVers(el, [n], ms, ([v]) => { const k = Math.round(v); voir.textContent = !n && !k ? 'Aucun lieu' : `Voir ${k} lieu${k > 1 ? 'x' : ''}`; });
    };
    filtres.forEach(f => f.addEventListener('click', () => { f.setAttribute('aria-pressed', f.getAttribute('aria-pressed') !== 'true'); montrer(350); }));
    queueMicrotask(() => montrer(0));
  });
}
```

```css demo
.stage { background: #cde8b4; }
```

```js demo
document.querySelector('.mi-filtres').compter = f => Math.round([48, 21, 7, 3, 1, 1, 0][f.length]);
```

**Pièges** : compter vraiment, tout de suite. Si le total tombe à zéro, dire quel filtre retirer plutôt que d'afficher une page vide.
