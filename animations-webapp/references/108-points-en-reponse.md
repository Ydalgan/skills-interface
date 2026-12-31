# 108. Points qui deviennent la réponse

**Essayer** : touche « Rejouer ».

**Tags** : chargement, texte

**Quand** : messagerie, assistant, aide en ligne.

**À dire à Claude** : « typing dots », les trois points deviennent la bulle de réponse.

**Mouvement mesuré** : les points rebondissent, puis la même bulle s'élargit en 0,3 s et les mots arrivent un par un, à 60 ms d'écart.

```html
<div class="mi-fil" role="log" aria-label="Conversation"><p class="moi">On mange à 20 h ?</p><p class="elle is-attente" data-texte="Déjà en route, à tout de suite !"><span class="points" role="img" aria-label="En train d'écrire"><i></i><i></i><i></i></span></p></div>
```

```css
.mi-fil { display: grid; gap: 12px; width: min(280px, 100%); color: #0d2b1f; } .mi-fil p { width: fit-content; max-width: 85%; margin: 0; padding: 11px 16px; border-radius: 20px; overflow: hidden; } .mi-fil .moi { justify-self: end; background: #077a55; color: #fff; border-bottom-right-radius: 6px; } .mi-fil .elle { background: #fff; border-bottom-left-radius: 6px; }
.mi-fil .points { display: flex; gap: 5px; padding: 8px 0; } .mi-fil .points i { width: 8px; height: 8px; border-radius: 50%; background: #077a55; animation: mi-point 1s infinite; } .mi-fil .points i:nth-child(2) { animation-delay: .14s; } .mi-fil .points i:nth-child(3) { animation-delay: .28s; }
.mi-fil .mot { display: inline-block; white-space: pre; animation: mi-mot .25s var(--fx-out) calc(.15s + var(--i) * 60ms) both; }
@keyframes mi-point { 0%, 60%, 100% { translate: 0; opacity: .5; } 30% { translate: 0 -5px; opacity: 1; } } @keyframes mi-mot { from { opacity: 0; translate: 0 6px; } }
@media (prefers-reduced-motion: reduce) { .mi-fil * { animation: none !important; } }
```

```js
// Remplace les points par la réponse, dans la même bulle.
function repondre(bulle, texte) {
  const avant = bulle.getBoundingClientRect();
  bulle.classList.remove('is-attente');
  bulle.replaceChildren(...texte.split(/(?<= )/).map((mot, i) => { const s = Object.assign(document.createElement('span'), { className: 'mot', textContent: mot }); s.style.setProperty('--i', i); return s; }));
  const apres = bulle.getBoundingClientRect();
  bulle.animate({ width: [avant.width + 'px', apres.width + 'px'], height: [avant.height + 'px', apres.height + 'px'] }, { duration: fxMs(300), easing: 'cubic-bezier(.22, 1, .36, 1)' });
}
```

```html demo
<button class="replay" type="button" style="border-color:#0d2b1f;color:#0d2b1f">Rejouer</button>
```

```css demo
.stage { background: #b3efcf; } .mi-fil { min-height: 130px; align-content: start; }
```

```js demo
(() => { const b = document.querySelector('.elle'), points = b.innerHTML; let id; const jouer = () => { clearTimeout(id); b.innerHTML = points; id = setTimeout(() => repondre(b, b.dataset.texte), 1600); }; document.querySelector('.stage > .replay').addEventListener('click', jouer); jouer(); })();
```

**Pièges** : ne pas faire durer les points pour faire joli : la réponse s'affiche dès qu'elle est là. Pour un texte très long, afficher par phrases plutôt que mot à mot.
