# 86. Scanner

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : lire un QR code, un code-barres, numériser un document.

**À dire à Claude** : « scan icon », une ligne balaie le code.

**Mouvement mesuré** : la ligne descend en 0,5 s et colore ce qu'elle touche, le cadre sursaute, puis la ligne remonte et tout redevient noir. 1,7 s.

```html
<button class="ic ic-scan" type="button" aria-label="Scanner un code"><svg viewBox="0 0 48 48" aria-hidden="true"><g class="cadre"><path d="M6 14V10a4 4 0 0 1 4-4h4M34 6h4a4 4 0 0 1 4 4v4"/><path class="bas" d="M42 34v4a4 4 0 0 1-4 4h-4M14 42h-4a4 4 0 0 1-4-4v-4"/></g><g class="haut"><rect x="14" y="14" width="8" height="8" rx="2"/><rect x="27" y="14" width="8" height="8" rx="2"/></g><g class="bas"><rect x="14" y="27" width="8" height="8" rx="2"/><path d="M28 28h.01M34 28h.01M31 31h.01M28 34h.01M34 34h.01"/></g><path class="ligne" d="M4 8h40"/></svg></button>
```

```css
.ic-scan .ligne { stroke: var(--accent); opacity: 0; } .ic-scan .cadre { transform-origin: center; }
.ic-scan[data-joue] .ligne { animation: ic-s1 1.7s ease-in-out; } .ic-scan[data-joue] :is(.haut, .cadre > path:first-child) { animation: ic-s2 1.7s; } .ic-scan[data-joue] .bas { animation: ic-s3 1.7s; } .ic-scan[data-joue] .cadre { animation: ic-s4 1.7s; }
@keyframes ic-s1 { 0% { translate: 0; opacity: 0; } 6% { translate: 0; opacity: 1; } 36%, 56% { translate: 0 32px; } 90% { translate: 0; opacity: 1; } 100% { translate: 0; opacity: 0; } }
@keyframes ic-s2 { 0%, 14% { stroke: currentColor; } 20%, 76% { stroke: var(--accent); } 84% { stroke: currentColor; } }
@keyframes ic-s3 { 0%, 24% { stroke: currentColor; } 30%, 62% { stroke: var(--accent); } 70% { stroke: currentColor; } }
@keyframes ic-s4 { 0%, 34% { scale: 1; } 42% { scale: 1.12; } 50%, 100% { scale: 1; } }
```

**Pièges** : pendant une vraie lecture, faire balayer la ligne en boucle et ne passer à l'orange qu'une fois le code reconnu.
