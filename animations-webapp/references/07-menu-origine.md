# 07. Menu qui sait d'où il vient

**Essayer** : ouvre et ferme le menu.

**Tags** : menu, bouton

**Quand** : menu contextuel, « Options », actions d'une ligne de tableau.

**Mouvement mesuré** : le menu naît du bouton et grandit depuis lui, dépasse d'environ 13 % puis se pose. Les entrées apparaissent l'une après l'autre (environ 60 ms d'écart). La fermeture le ravale vers le bouton, plus vite (environ 0,15 s).

```html
<div class="fx-menu">
  <button class="fx-menu__trigger fx-focus" type="button" aria-haspopup="menu" aria-expanded="false">Options</button>
  <div class="fx-menu__panel" role="menu" aria-label="Options">
    <button role="menuitem" type="button" tabindex="-1">Renommer</button>
    <button role="menuitem" type="button" tabindex="-1">Dupliquer</button>
    <button role="menuitem" type="button" tabindex="-1">Partager</button>
    <button role="menuitem" type="button" tabindex="-1">Archiver</button>
  </div>
</div>
```

```css
.fx-menu { position: relative; display: inline-block; }
.fx-menu__trigger { padding: 10px 22px; border: 0; border-radius: 99px; background: var(--fx-paper); color: var(--fx-ink); font: inherit; font-weight: 600; cursor: pointer; transition: scale .15s; }
.fx-menu__trigger:active { scale: .95; }
.fx-menu__panel { position: absolute; z-index: 20; top: calc(100% + 8px); left: 0; min-width: 170px; padding: 6px; border-radius: 14px; background: var(--fx-ink); transform-origin: var(--fx-ox, 30px) var(--fx-oy, -20px); scale: 0; opacity: 0; visibility: hidden; transition: scale .15s ease-in, opacity .08s linear .07s, visibility 0s .15s; }
.fx-menu.is-up .fx-menu__panel { top: auto; bottom: calc(100% + 8px); }
.fx-menu.is-end .fx-menu__panel { left: auto; right: 0; }
.fx-menu.is-open .fx-menu__panel { scale: 1; opacity: 1; visibility: visible; transition: scale .5s var(--fx-spring), opacity .08s, visibility 0s; }
.fx-menu__panel [role=menuitem] { display: block; width: 100%; padding: 10px 12px; border: 0; border-radius: 9px; background: none; color: var(--fx-paper); font: inherit; font-size: 15px; text-align: left; cursor: pointer; }
.fx-menu__panel [role=menuitem]:is(:hover, :focus-visible) { background: rgb(255 255 255 / .16); outline: none; }
.fx-menu.is-open [role=menuitem] { animation: fx-item .2s ease-out calc(60ms + var(--i) * 45ms) backwards; }
@keyframes fx-item { from { opacity: 0; translate: 0 -5px; } }
@media (prefers-reduced-motion: reduce) {
  .fx-menu__panel, .fx-menu.is-open .fx-menu__panel { scale: 1; transition: none; }
  .fx-menu.is-open [role=menuitem] { animation: none; }
}
```

```js
function initMenu(root = document) {
  root.querySelectorAll('.fx-menu').forEach(menu => {
    const trigger = menu.querySelector('.fx-menu__trigger'), panel = menu.querySelector('.fx-menu__panel');
    const items = [...panel.querySelectorAll('[role=menuitem]')];
    items.forEach((it, i) => it.style.setProperty('--i', i));
    const isOpen = () => menu.classList.contains('is-open');
    const outside = e => { if (!menu.contains(e.target)) close(false); };
    const open = (index = 0) => {
      const b = trigger.getBoundingClientRect(), w = panel.offsetWidth, h = panel.offsetHeight; // offset* ignore scale
      const up = b.bottom + h + 8 > innerHeight && b.top > h + 8, end = b.left + w > innerWidth;
      menu.classList.toggle('is-up', up);
      menu.classList.toggle('is-end', end);
      panel.style.setProperty('--fx-ox', (end ? w - b.width / 2 : b.width / 2) + 'px'); // centre du bouton
      panel.style.setProperty('--fx-oy', (up ? h + 8 + b.height / 2 : -8 - b.height / 2) + 'px');
      menu.classList.add('is-open');
      trigger.setAttribute('aria-expanded', 'true');
      items.at(index).focus({ preventScroll: true });
      document.addEventListener('pointerdown', outside);
    };
    const close = (refocus = true) => {
      menu.classList.remove('is-open');
      trigger.setAttribute('aria-expanded', 'false');
      document.removeEventListener('pointerdown', outside);
      if (refocus) trigger.focus({ preventScroll: true });
    };
    trigger.addEventListener('click', () => (isOpen() ? close() : open()));
    trigger.addEventListener('keydown', e => {
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); e.stopPropagation(); open(e.key === 'ArrowUp' ? -1 : 0); }
    });
    panel.addEventListener('click', e => { if (e.target.closest('[role=menuitem]')) close(); });
    menu.addEventListener('keydown', e => {
      if (!isOpen()) return;
      const i = items.indexOf(document.activeElement), n = items.length;
      const to = { ArrowDown: (i + 1) % n, ArrowUp: (i - 1 + n) % n, Home: 0, End: n - 1 }[e.key];
      if (to !== undefined) { e.preventDefault(); items[to].focus(); }
      if (e.key === 'Escape') { e.stopPropagation(); close(); }
      if (e.key === 'Tab') close(false);
    });
  });
}
```

```css demo
.stage:has(.fx-menu) { align-content: start; padding-top: 24px; }
```

**Pièges** : un parent en `overflow: hidden` (tableau défilant) coupe le menu ; le placer alors dans l'attribut `popover` ou un portail, et recalculer l'origine depuis le rectangle du bouton. Une entrée destructive garde sa confirmation.
