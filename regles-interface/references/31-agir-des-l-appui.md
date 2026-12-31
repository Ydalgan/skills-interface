# 31. Agir dès l'appui

**Essayer** : appuie, garde le doigt une seconde, puis relâche.

**Tags** : performance, bouton, tactile

**Quand** : commandes répétées et sans danger : plus et moins, lecture, onglet, touche d'un clavier, outil de dessin.

**À dire à Claude** : « déclenche au pointer down, pas au clic ».

**Règle** : un clic n'est compté qu'au relâchement du doigt. Agir dès l'appui fait gagner la durée de l'appui, environ 100 ms à chaque fois selon la vidéo. L'aperçu mesure la tienne.

```html
<div class="demo-boite fx-tot">
  <button class="fx-focus" type="button">Ajouter</button><output>0</output>
  <div class="fx-tot__ligne" aria-hidden="true"><i></i><span>appui</span><span>clic</span></div><p role="status">Appuie sur le bouton</p>
</div>
```

```css
.fx-tot button { touch-action: manipulation; } /* pas d'attente d'un double appui */
```

```js
function desLAppui(bouton, agir) {
  let fait = false;
  bouton.addEventListener('pointerdown', e => { if (e.button === 0 && !bouton.disabled) { fait = true; agir(e); } });
  bouton.addEventListener('click', e => { if (!fait || e.detail === 0) agir(e); fait = false; }); // clavier et lecteurs d'écran passent par ici
  addEventListener('pointerup', () => setTimeout(() => { fait = false; })); // relâché ailleurs : pas de clic à ignorer
}
```

```css demo
.fx-tot { display: grid; grid-template-columns: 1fr 74px; gap: 14px; align-items: center; width: min(300px, 100%); } .fx-tot button { min-height: 56px; border: 0; border-radius: 12px; background: #12703f; color: #fff; font: inherit; font-size: 18px; font-weight: 600; cursor: pointer; } .fx-tot button:active { scale: .97; } .fx-tot output { font-size: 38px; font-weight: 700; text-align: center; font-variant-numeric: tabular-nums; }
.fx-tot__ligne { position: relative; grid-column: 1 / -1; display: flex; justify-content: space-between; padding-top: 18px; font-size: 14px; } .fx-tot__ligne::before, .fx-tot__ligne i { content: ""; position: absolute; top: 4px; left: 0; width: 100%; height: 6px; border-radius: 9px; background: #dfe3e9; } .fx-tot__ligne i { width: 0; background: #12703f; } .fx-tot p { grid-column: 1 / -1; margin: 0; min-height: 1.5em; font-weight: 600; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-tot'), bouton = el.querySelector('button'), nombre = el.querySelector('output'), barre = el.querySelector('i'), texte = el.querySelector('p'); let t = 0;
  desLAppui(bouton, e => { nombre.textContent = Number(nombre.textContent) + 1; t = e.type === 'pointerdown' ? performance.now() : 0; barre.style.width = 0; if (t) texte.textContent = 'Déjà ajouté'; });
  bouton.addEventListener('click', () => { if (!t) { texte.textContent = 'Ajouté au clavier'; return; } const ms = Math.round(performance.now() - t); barre.style.width = Math.min(100, ms / 5) + '%'; texte.textContent = `${ms} ms gagnées sur le clic`; });
})();
```

**Pièges** : jamais pour payer, envoyer, supprimer ou ouvrir un lien : en relâchant à côté, on doit pouvoir changer d'avis. Dans une liste qui défile, le doigt appuie aussi pour faire défiler : garder le clic. Au minimum, montrer l'appui tout de suite avec `:active`, partout.
