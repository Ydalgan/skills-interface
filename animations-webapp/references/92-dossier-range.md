# 92. Feuille rangée

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : ranger un document, archiver, enregistrer dans une collection.

**À dire à Claude** : « save to folder », une feuille tombe dans le dossier qui se referme.

**Mouvement mesuré** : le devant du dossier s'ouvre, la feuille orange descend dedans, le devant se referme en orange puis redevient noir. 1,8 s.

```html
<button class="ic ic-dossier" type="button" aria-label="Ranger dans un dossier"><svg viewBox="0 0 48 48" aria-hidden="true"><path class="plein" d="M6 38V13a3 3 0 0 1 3-3h9l5 6h16a3 3 0 0 1 3 3v19"/><g class="feuille"><rect class="plein" x="14" y="8" width="20" height="20" rx="3"/><path d="M19 15h10M19 21h6"/></g><path class="plein devant" d="M6 23h36v16a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3z"/></svg></button>
```

```css
.ic-dossier .feuille { stroke: var(--accent); opacity: 0; } .ic-dossier .devant { transform-origin: 24px 42px; }
.ic-dossier[data-joue] .feuille { animation: ic-f1 1.8s; } .ic-dossier[data-joue] .devant { animation: ic-f2 1.8s ease-in-out; }
@keyframes ic-f1 { 0% { translate: 0 -14px; rotate: -10deg; opacity: 0; } 14%, 26% { translate: 0 -8px; rotate: -8deg; opacity: 1; animation-timing-function: ease-in; } 46%, 60% { translate: 0 12px; rotate: 0deg; opacity: 1; } 61%, 100% { translate: 0 12px; opacity: 0; } }
@keyframes ic-f2 { 0% { d: path("M6 23h36v16a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3z"); } 14%, 44% { d: path("M3 29h42l-3 10a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3z"); stroke: currentColor; } 58% { d: path("M6 23h36v16a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3z"); stroke: var(--accent); } 64% { scale: 1.03 .95; } 72% { scale: 1; } 84% { stroke: var(--accent); } 100% { d: path("M6 23h36v16a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3z"); stroke: currentColor; } }
```

**Pièges** : dire ensuite où c'est rangé (« Enregistré dans Devis 2027 ») avec un moyen d'annuler.
