# 00. Socle commun

Rien à copier dans un projet : ces fiches décrivent des skills publiés par d'autres.

```css demo
.conv { display: grid; gap: 10px; width: min(330px, 100%); font-size: 15px; }
.conv p { margin: 0; }
.conv__toi { justify-self: end; max-width: 92%; padding: 10px 14px; border-radius: 16px 16px 4px 16px; background: #fff; color: #16181d; }
.conv__toi b { color: #1756a8; }
.conv details { border-radius: 16px 16px 16px 4px; background: #16181d; color: #fff; }
.conv summary { padding: 11px 14px; font-weight: 600; cursor: pointer; }
.conv details > :not(summary) { margin: 0; padding: 0 14px 12px; list-style-position: inside; }
.conv ul, .conv ol { display: grid; gap: 3px; }
```
