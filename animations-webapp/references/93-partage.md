# 93. Partage qui se ramifie

**Essayer** : touche l'icône.

**Tags** : icône, bouton

**Quand** : partager une page, inviter quelqu'un, envoyer un lien.

**À dire à Claude** : « share icon », les points se rassemblent, repartent et se remplissent.

**Mouvement mesuré** : les trois points rentrent dans un seul, qui ressort en orange ; les branches repoussent et les points se remplissent de gauche à droite. 1,9 s.

```html
<button class="ic ic-partage" type="button" aria-label="Partager"><svg viewBox="0 0 48 48" aria-hidden="true"><path class="lien haut" d="M16 21.5L32 13"/><path class="lien bas" d="M16 26.5L32 35"/><circle class="haut plein" cx="36" cy="11" r="5"/><circle class="bas plein" cx="36" cy="37" r="5"/><circle class="gauche plein" cx="12" cy="24" r="5"/><path class="coeur" d="M12 24h.01"/><path class="coeur loin" d="M36 11h.01M36 37h.01"/></svg></button>
```

```css
.ic-partage .coeur { stroke: var(--accent); stroke-width: 6; opacity: 0; } .ic-partage .gauche, .ic-partage .lien { transform-origin: 12px 24px; }
.ic-partage[data-joue] circle { animation: ic-r1 1.9s cubic-bezier(.4, 0, .2, 1); } .ic-partage[data-joue] .haut { --x: -12px; --y: 13px; } .ic-partage[data-joue] .bas { --x: -12px; --y: -13px; } .ic-partage[data-joue] .gauche { --x: 12px; --y: 0px; }
.ic-partage[data-joue] .lien { animation: ic-r2 1.9s cubic-bezier(.4, 0, .2, 1); } .ic-partage[data-joue] .coeur { animation: ic-r3 1.9s .1s; } .ic-partage[data-joue] .loin { animation-delay: .28s; }
@keyframes ic-r1 { 0% { translate: 0; } 18% { translate: var(--x) var(--y); stroke: currentColor; } 24% { translate: var(--x) var(--y); stroke: var(--accent); } 42%, 100% { translate: 0; } 80% { stroke: var(--accent); } 96% { stroke: currentColor; } }
@keyframes ic-r2 { 0% { translate: 0; scale: 1; opacity: 1; } 16% { translate: 12px 0; scale: 0; opacity: 0; } 24% { translate: 12px 0; scale: 0; opacity: 0; stroke: var(--accent); } 42%, 100% { translate: 0; scale: 1; opacity: 1; } 80% { stroke: var(--accent); } 96% { stroke: currentColor; } }
@keyframes ic-r3 { 0%, 42% { opacity: 0; } 50%, 72% { opacity: 1; } 82%, 100% { opacity: 0; } }
```

**Pièges** : sur téléphone, le vrai menu de partage s'ouvre par-dessus et cache l'icône : ne pas l'attendre pour ouvrir.
