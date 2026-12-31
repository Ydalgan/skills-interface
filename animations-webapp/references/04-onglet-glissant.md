# 04. Onglet glissant

**Essayer** : passe d'un onglet à l'autre.

**Tags** : navigation, menu

**Quand** : 2 à 5 onglets ou un sélecteur segmenté. Au-delà, préférer une liste ou un menu.

**Mouvement mesuré** : le bord avant de la pastille part le premier (environ 0,2 s), le bord arrière le rejoint ensuite (environ 0,25 s). La pastille s'étire donc entre les deux onglets. Le texte change de couleur exactement là où passe la pastille.

```html
<div class="fx-tabs" role="tablist" aria-label="Navigation">
  <button class="fx-tabs__tab" role="tab" type="button" aria-selected="true">Accueil</button>
  <button class="fx-tabs__tab" role="tab" type="button" aria-selected="false">Projets</button>
  <button class="fx-tabs__tab" role="tab" type="button" aria-selected="false">Contact</button>
</div>
```

```css
@property --fx-l { syntax: '<length>'; inherits: false; initial-value: 0px; }
@property --fx-r { syntax: '<length>'; inherits: false; initial-value: 0px; }
.fx-tabs { position: relative; display: inline-flex; padding: 4px; border-radius: 99px; background: var(--fx-track); }
.fx-tabs__tab, .fx-tabs__over span { padding: 11px 20px; border: 0; background: none; color: var(--fx-paper); font: inherit; font-weight: 600; line-height: 1.2; white-space: nowrap; }
.fx-tabs__tab { border-radius: 99px; cursor: pointer; }
.fx-tabs__tab:focus-visible { outline: 3px solid var(--fx-focus); outline-offset: 5px; }
.fx-tabs__over { position: absolute; inset: 0; display: flex; padding: 4px; border-radius: inherit; background: var(--fx-paper); pointer-events: none; clip-path: inset(4px var(--fx-r) 4px var(--fx-l) round 99px); }
.fx-tabs__over span { color: var(--fx-ink); }
.fx-tabs__over.is-right { transition: --fx-r .24s var(--fx-out), --fx-l .3s var(--fx-out) .13s; }
.fx-tabs__over.is-left { transition: --fx-l .24s var(--fx-out), --fx-r .3s var(--fx-out) .13s; }
@media (prefers-reduced-motion: reduce) { .fx-tabs__over { transition: none !important; } }
```

```js
function initTabs(root = document) {
  root.querySelectorAll('.fx-tabs').forEach(list => {
    const tabs = [...list.querySelectorAll('[role=tab]')];
    const over = Object.assign(document.createElement('div'), { className: 'fx-tabs__over' });
    over.setAttribute('aria-hidden', 'true');
    tabs.forEach(t => over.append(Object.assign(document.createElement('span'), { textContent: t.textContent })));
    list.append(over);
    let current = Math.max(0, tabs.findIndex(t => t.getAttribute('aria-selected') === 'true'));
    const place = () => {
      const t = tabs[current];
      over.style.setProperty('--fx-l', t.offsetLeft + 'px');
      over.style.setProperty('--fx-r', list.offsetWidth - t.offsetLeft - t.offsetWidth + 'px');
    };
    const select = (i, focus) => {
      if (i !== current) {
        over.classList.toggle('is-right', i > current);
        over.classList.toggle('is-left', i < current);
        current = i;
        list.dispatchEvent(new CustomEvent('fx:change', { bubbles: true, detail: { index: i } }));
      }
      tabs.forEach((t, k) => { t.setAttribute('aria-selected', k === i); t.tabIndex = k === i ? 0 : -1; });
      if (focus) tabs[i].focus();
      place();
    };
    tabs.forEach((t, i) => t.addEventListener('click', () => select(i)));
    list.addEventListener('keydown', e => {
      const n = tabs.length, to = { ArrowRight: (current + 1) % n, ArrowLeft: (current - 1 + n) % n, Home: 0, End: n - 1 }[e.key];
      if (to !== undefined) { e.preventDefault(); select(to, true); }
    });
    new ResizeObserver(() => { over.classList.remove('is-right', 'is-left'); place(); }).observe(list);
    select(current);
  });
}
```

**Pièges** : relier chaque onglet à son panneau (`aria-controls`, `role="tabpanel"`). Si les entrées changent d'URL, utiliser `<nav>` avec des liens et `aria-current="page"`, pas `role="tab"`. Le calque copie le texte : un onglet avec icône ou compteur demande de cloner son contenu.
