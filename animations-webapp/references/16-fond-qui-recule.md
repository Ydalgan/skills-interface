# 16. Fond qui recule

**Essayer** : clique sur « Renommer », puis valide.

**Tags** : navigation

**Quand** : une fenêtre demande une réponse et tout le reste doit se taire : renommer, confirmer, saisir un montant. Pas pour un simple menu.

**Mouvement mesuré** : le fond s'assombrit et se floute au moment où la fenêtre arrive. La fermeture prend 0,15 s environ. Le léger recul du fond est un ajout.

```html
<div class="fx-stage">
  <div class="fx-stage__fond"><i></i><i></i><i></i><i></i><i></i><i></i></div>
  <button class="fx-stage__ouvrir fx-focus" type="button">Renommer</button>
  <dialog class="fx-stage__fenetre" aria-label="Renommer le projet">
    <form method="dialog"><label>Nom du projet<input value="Lancement printemps" autocomplete="off"></label><button>Enregistrer</button></form>
  </dialog>
</div>
```

```css
.fx-stage { position: relative; display: grid; place-items: center; width: min(320px, 100%); height: 240px; }
.fx-stage__fond { position: absolute; inset: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; transition: scale .35s var(--fx-out); }
.fx-stage__fond.is-back { scale: .95; }
.fx-stage__fond i { border-radius: 12px; background: #f6ad7b; }
.fx-stage__fond i:nth-child(2) { background: #8fb4ea; } .fx-stage__fond i:nth-child(3) { background: #cbcb8c; } .fx-stage__fond i:nth-child(4) { background: #8fc6ad; } .fx-stage__fond i:nth-child(5) { background: #efafc4; } .fx-stage__fond i:nth-child(6) { background: #bfaae8; }
.fx-stage__ouvrir, .fx-stage__fenetre button { padding: 12px 20px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
.fx-stage__ouvrir { position: relative; }
.fx-stage__fenetre { width: min(270px, 90vw); padding: 18px; border: 0; border-radius: 16px; background: #fff; color: #16181d; box-shadow: 0 20px 60px #0006; opacity: 0; scale: .95; transition: opacity .15s, scale .15s, display .15s allow-discrete, overlay .15s allow-discrete; }
.fx-stage__fenetre[open] { opacity: 1; scale: 1; transition-duration: .25s; transition-timing-function: var(--fx-out); }
.fx-stage__fenetre::backdrop { background: #0a0c1000; transition: background .2s, backdrop-filter .2s, display .2s allow-discrete, overlay .2s allow-discrete; }
.fx-stage__fenetre[open]::backdrop { background: #0a0c1080; -webkit-backdrop-filter: blur(5px); backdrop-filter: blur(5px); }
@starting-style { .fx-stage__fenetre[open] { opacity: 0; scale: .95; } .fx-stage__fenetre[open]::backdrop { background: #0a0c1000; backdrop-filter: blur(0); } }
.fx-stage__fenetre form { display: grid; gap: 12px; }
.fx-stage__fenetre label { display: grid; gap: 6px; font-weight: 700; }
.fx-stage__fenetre input { min-width: 0; padding: 10px 12px; border: 1px solid #aab0bb; border-radius: 8px; font: inherit; }
@media (prefers-reduced-motion: reduce) { .fx-stage *, .fx-stage__fenetre::backdrop { transition: none !important; } .fx-stage__fond.is-back { scale: 1; } }
```

```js
function initStage(root = document) {
  root.querySelectorAll('.fx-stage').forEach(el => {
    const fond = el.querySelector('.fx-stage__fond'), fenetre = el.querySelector('.fx-stage__fenetre');
    el.querySelector('.fx-stage__ouvrir').addEventListener('click', () => { fenetre.showModal(); fond.classList.add('is-back'); });
    fenetre.addEventListener('click', e => { const r = fenetre.getBoundingClientRect(); if (e.clientX && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) fenetre.close(); });
    fenetre.addEventListener('close', () => fond.classList.remove('is-back'));
  });
}
```

**Pièges** : utiliser `<dialog>` et `showModal()`, qui gèrent la touche Échap, le retour du focus et le blocage du fond. Si la fenêtre contient une saisie en cours, ne pas fermer au clic à l'extérieur sans prévenir.
