# 38. Secouer pour annuler

**Essayer** : écris un message, puis simule la secousse.

**Tags** : tactile, erreur

**Quand** : application de notes ou de messages sur téléphone, en plus d'un bouton « Annuler ». Sur iPhone, ce geste est connu depuis longtemps mais peu de gens y pensent.

**À dire à Claude** : « secouer le téléphone pour annuler la saisie ».

**Règle** : une vraie secousse, plusieurs allers-retours en moins d'une seconde, propose d'annuler. Elle ne supprime jamais directement : une question courte nomme ce qui va disparaître.

```html
<div class="fx-secousse demo-boite">
  <label>Message<input type="text" value="Bonjour à tous" autocomplete="off"></label>
  <p role="status">Le message est prêt.</p>
  <div class="fx-secousse__question" hidden><b>Annuler la saisie ?</b><div><button class="fx-focus" type="button" data-annuler>Annuler la saisie</button><button class="fx-focus" type="button" data-garder>Garder</button></div></div>
  <button class="fx-focus" type="button" data-secouer>Simuler la secousse</button>
</div>
```

```css
.fx-secousse.est-secoue { animation: fx-secousse .45s; }
@keyframes fx-secousse { 20%, 60% { translate: -9px 0; rotate: -1.5deg; } 40%, 80% { translate: 9px 0; rotate: 1.5deg; } }
@media (prefers-reduced-motion: reduce) { .fx-secousse.est-secoue { animation: none; } }
```

```js
// À lancer depuis un clic : l'iPhone demande l'autorisation. Retourne vrai si le téléphone écoute.
async function ecouterSecousse(agir, force = 14) {
  if (typeof DeviceMotionEvent === 'undefined') return false;
  if (DeviceMotionEvent.requestPermission && await DeviceMotionEvent.requestPermission().catch(() => 'denied') !== 'granted') return false;
  let sens = 0, tours = [], repos = 0;
  addEventListener('devicemotion', e => {
    const a = e.acceleration?.x ?? 0, t = performance.now();
    if (Math.abs(a) < force || Math.sign(a) === sens || t < repos) return;
    sens = Math.sign(a); tours = [...tours.filter(x => t - x < 900), t];
    if (tours.length >= 4) { tours = []; repos = t + 1500; agir(); }
  });
  return true;
}
function proposerAnnulation(el) {
  const champ = el.querySelector('input'), question = el.querySelector('.fx-secousse__question');
  if (!champ.value || !question.hidden) return;
  question.hidden = false; question.querySelector('[data-garder]').focus();
}
function initSecousse(root = document) {
  root.querySelectorAll('.fx-secousse').forEach(el => {
    const champ = el.querySelector('input'), question = el.querySelector('.fx-secousse__question'), statut = el.querySelector('[role=status]');
    const fermer = texte => { question.hidden = true; statut.textContent = texte; champ.focus({ preventScroll: true }); };
    el.querySelector('[data-annuler]').addEventListener('click', () => { champ.value = ''; fermer('Saisie annulée.'); });
    el.querySelector('[data-garder]').addEventListener('click', () => fermer('Message gardé.'));
  });
}
```

```css demo
.fx-secousse { position: relative; display: grid; gap: 12px; width: min(300px, 100%); } .fx-secousse label { display: grid; gap: 5px; font-weight: 600; } .fx-secousse input { width: 100%; min-height: 46px; padding: 0 12px; border: 1.5px solid #aab0ba; border-radius: 10px; font: inherit; font-weight: 400; font-size: 16px; } .fx-secousse p { margin: 0; }
.fx-secousse button { min-height: 44px; padding: 0 12px; border: 0; border-radius: 10px; background: #e4e8ef; color: #16181d; font: inherit; font-weight: 600; cursor: pointer; } .fx-secousse__question { position: absolute; inset: 0; display: grid; place-content: center; justify-items: center; gap: 16px; border-radius: inherit; background: #fff; font-size: 18px; } .fx-secousse__question[hidden] { display: none; } .fx-secousse__question div { display: grid; gap: 8px; font-size: 16px; } .fx-secousse [data-annuler] { background: #1f4fc4; color: #fff; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-secousse'); let ecoute = false;
  el.querySelector('[data-secouer]').addEventListener('click', async () => {
    if (!ecoute) { ecoute = true; ecouterSecousse(() => proposerAnnulation(el)); } // et maintenant le vrai geste marche aussi, si l'appareil l'accepte
    if (!el.querySelector('input').value) { el.querySelector('[role=status]').textContent = 'Écris d\'abord un message.'; return; }
    el.classList.add('est-secoue'); setTimeout(() => { el.classList.remove('est-secoue'); proposerAnnulation(el); }, 460);
  });
})();
```

**Pièges** : jamais la seule façon d'annuler : certaines personnes ne peuvent pas secouer, d'autres tremblent. Garder un bouton (REGLE-15) et un réglage pour couper le geste. L'iPhone propose déjà « Annuler la frappe » dans ses propres champs : vérifier que les deux questions ne s'affichent pas ensemble. Il faut une page en https.
