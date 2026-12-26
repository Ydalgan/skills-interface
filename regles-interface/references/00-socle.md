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
```
