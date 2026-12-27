# 00. Socle commun

À inclure une fois si le projet n'a pas déjà l'équivalent.

```css
:root { --fx-focus: #2f6fed; }
.fx-focus:focus-visible { outline: 3px solid var(--fx-focus); outline-offset: 3px; }
.fx-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
```

```css demo
.demo-duo { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; width: min(400px, 100%); }
.demo-duo > div, .demo-boite { padding: 14px; border-radius: 14px; background: #fff; color: #16181d; }
.demo-duo > div { display: grid; align-content: start; gap: 10px; min-height: 200px; font-size: 14px; }
.demo-duo b { font-size: 14px; }
.demo-essai { display: grid; gap: 10px; width: min(300px, 100%); }
.demo-regle { justify-self: center; display: flex; align-items: center; gap: 8px; min-height: 36px; font-size: 14px; font-weight: 600; cursor: pointer; }
.demo-regle input { width: 20px; height: 20px; margin: 0; accent-color: #fff; }
.demo-essai:has(.demo-regle input:checked) .demo-avant, .demo-essai:not(:has(.demo-regle input:checked)) .demo-apres { display: none; }
```

```js demo
// Case « Règle appliquée » : pose ou retire la classe de la fiche.
document.querySelectorAll('.demo-regle input').forEach(c => c.addEventListener('change', () =>
  c.closest('.demo-essai').querySelectorAll('[data-classe]').forEach(el => el.classList.toggle(el.dataset.classe, c.checked))));
```
