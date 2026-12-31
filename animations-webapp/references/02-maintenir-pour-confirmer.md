# 02. Maintenir pour confirmer

**Essayer** : garde le bouton appuyé, puis relâche avant la fin.

**Tags** : bouton, confirmation

**Quand** : action destructive fréquente, là où une fenêtre de confirmation serait lourde. Pour une suppression rare et irréversible, garder une vraie confirmation qui nomme l'objet.

**Mouvement mesuré** : appui, bouton à 96,5 %, libellé « Maintiens… », remplissage linéaire de gauche à droite (rythme d'environ 1,5 s au total). Au relâchement, le remplissage repart en 0,3 s : l'annulation est plus rapide que l'action.

**Variante** : pour un envoi d'argent ou une action positive, la vidéo « 11 app buttons » garde le même geste (1,5 s environ), écrit « Relâche pour annuler » sous le bouton, puis passe au vert avec le résultat (« Envoyé à Maya »). Changer alors les couleurs `--fx-danger*` et `data-done`.

**Filet de sécurité** : le « Hold to confirm » de [dqnamo.com/lab](https://dqnamo.com/lab/hold-to-confirm) remplace ensuite le bouton par « Projet supprimé » et un lien « Annuler ». À reprendre quand la suppression peut être rattrapée, voir REGLE-15.

**Écart volontaire** : dans la vidéo le texte devient illisible pendant le remplissage. Ici un second calque porte le texte inversé, donc chaque lettre reste contrastée.

**À dire à Claude** : « hold to confirm » : le bouton se remplit, relâcher trop tôt annule.

```html
<button class="fx-hold fx-focus" type="button" data-label="Supprimer" data-hold="Maintiens…" data-done="Supprimé">
  <span class="fx-hold__label">Supprimer</span>
</button>
```

```css
.fx-hold { position: relative; min-width: 190px; padding: 16px 32px; border: 0; border-radius: 99px; background: var(--fx-danger-bg); color: var(--fx-danger); font: inherit; font-weight: 600; cursor: pointer; overflow: hidden; touch-action: none; user-select: none; -webkit-user-select: none; -webkit-touch-callout: none; transition: scale .2s var(--fx-out); }
.fx-hold.is-holding { scale: .965; }
.fx-hold__fill { position: absolute; inset: 0; display: grid; place-items: center; background: var(--fx-danger); color: var(--fx-danger-bg); clip-path: inset(0 100% 0 0); }
@media (prefers-reduced-motion: reduce) { .fx-hold { transition: none; } .fx-hold.is-holding { scale: 1; } }
```

```js
function initHold(root = document, duration = 1500) {
  root.querySelectorAll('.fx-hold').forEach(btn => {
    const label = btn.querySelector('.fx-hold__label');
    const fill = Object.assign(document.createElement('span'), { className: 'fx-hold__fill' });
    fill.setAttribute('aria-hidden', 'true');
    btn.append(fill);
    const setText = t => { label.textContent = fill.textContent = t; };
    setText(btn.dataset.label);
    let anim, done = false;

    const confirmed = () => {
      done = true;
      btn.classList.remove('is-holding');
      setText(btn.dataset.done);
      btn.dispatchEvent(new CustomEvent('fx:confirm', { bubbles: true }));
    };
    const start = () => {
      if (done) return;
      btn.classList.add('is-holding');
      setText(btn.dataset.hold);
      if (!anim || anim.playState === 'idle') {
        anim = fill.animate({ clipPath: ['inset(0 100% 0 0)', 'inset(0 0% 0 0)'] }, { duration, fill: 'forwards' });
        anim.onfinish = () => (anim.playbackRate > 0 ? confirmed() : anim.cancel());
      } else { anim.playbackRate = 1; anim.play(); }
    };
    const stop = () => {
      if (done || !btn.classList.contains('is-holding')) return;
      btn.classList.remove('is-holding');
      setText(btn.dataset.label);
      if (!anim.currentTime) return anim.cancel(); // sinon play() en arrière repartirait de la fin
      anim.playbackRate = -Math.max(1, anim.currentTime / 300);
      anim.play();
    };

    btn.addEventListener('pointerdown', e => { if (e.button === 0) { btn.setPointerCapture(e.pointerId); start(); } });
    ['pointerup', 'pointercancel', 'blur'].forEach(t => btn.addEventListener(t, stop));
    btn.addEventListener('contextmenu', e => e.preventDefault());
    btn.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); if (!e.repeat) start(); } });
    btn.addEventListener('keyup', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); stop(); } });
    // Lecteur d'écran ou commande vocale : clic sans maintien possible, donc confirmation classique.
    btn.addEventListener('click', e => { if (e.detail === 0 && !done && confirm(btn.dataset.label + ' ?')) confirmed(); });
    btn.fxReset = () => { done = false; anim?.cancel(); setText(btn.dataset.label); };
  });
}
```

```js demo
document.querySelector('.fx-hold').addEventListener('fx:confirm', e => setTimeout(() => e.target.fxReset(), 1500));
```

**Pièges** : lancer la suppression dans `fx:confirm`, jamais dans `click`. Le serveur vérifie quand même les droits. Appeler `fxReset()` si la requête échoue.
