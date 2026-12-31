# 13. Montrer les raccourcis

**Essayer** : passe sur les outils, ou appuie sur P, G ou T.

**Tags** : clavier, bouton

**Quand** : une application utilisée tous les jours, au clavier. On reconnaît plus facilement qu'on ne se rappelle : personne n'apprend une liste de raccourcis, mais on retient celui que l'on voit à chaque clic.

**Règle** : écrire le raccourci à droite de chaque entrée de menu, et dans l'infobulle de chaque icône. La même idée vaut ailleurs : montrer les dernières recherches, les valeurs possibles, le format attendu.

```html
<div class="fx-outils" role="toolbar" aria-label="Dessin">
  <button type="button" data-touche="P" data-nom="Plume" aria-pressed="true"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l4-1L19 8l-3-3L5 16zM14 7l3 3"/></svg></button>
  <button type="button" data-touche="G" data-nom="Gomme" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 19l-5-5L14 4l6 6-9 9zM8 10l6 6M9 19h11"/></svg></button>
  <button type="button" data-touche="T" data-nom="Texte" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7V5h14v2M12 5v14M9 19h6"/></svg></button>
</div>
```

```css
.fx-outils { display: flex; gap: 6px; padding: 8px; border-radius: 16px; background: #fff; }
.fx-outils button { position: relative; display: grid; place-items: center; width: 52px; height: 52px; border: 0; border-radius: 10px; background: none; color: #16181d; cursor: pointer; }
.fx-outils button[aria-pressed=true] { background: #16181d; color: #fff; }
.fx-outils svg { width: 24px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.fx-bulle { position: absolute; bottom: calc(100% + 16px); display: flex; gap: 8px; align-items: center; padding: 6px 8px 6px 12px; border-radius: 9px; background: #16181d; color: #fff; font-size: 14px; white-space: nowrap; opacity: 0; pointer-events: none; transition: opacity .12s; }
button:is(:hover, :focus-visible) > .fx-bulle { opacity: 1; }
kbd { min-width: 24px; padding: 2px 6px; border-radius: 6px; background: #fff; color: #16181d; font: 600 13px/1.4 inherit; font-family: inherit; text-align: center; }
```

```js
function initOutils(root = document) {
  root.querySelectorAll('.fx-outils').forEach(barre => {
    const outils = [...barre.querySelectorAll('[data-touche]')];
    outils.forEach(b => {
      const bulle = Object.assign(document.createElement('span'), { className: 'fx-bulle', textContent: b.dataset.nom });
      bulle.append(Object.assign(document.createElement('kbd'), { textContent: b.dataset.touche }));
      bulle.setAttribute('aria-hidden', 'true');
      b.append(bulle);
      b.setAttribute('aria-label', b.dataset.nom); b.setAttribute('aria-keyshortcuts', b.dataset.touche);
      b.addEventListener('click', () => outils.forEach(o => o.setAttribute('aria-pressed', o === b)));
    });
    document.addEventListener('keydown', e => {
      if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest('input, textarea, select, [contenteditable]')) return; // on écrit : la lettre reste une lettre
      outils.find(b => b.dataset.touche === e.key.toUpperCase())?.click();
    });
  });
}
```

```css demo
.stage:has(.fx-outils) { padding-top: 60px; }
```

**Pièges** : ne pas reprendre un raccourci du navigateur (Ctrl T, Ctrl W, Ctrl N). Une infobulle n'existe pas au doigt : sur téléphone, écrire le nom sous l'icône. Prévoir de pouvoir désactiver les raccourcis d'une seule lettre, qui gênent la commande vocale. Écrire ⌘ sur Mac et Ctrl ailleurs.
