# 06. Bouton qui devient une barre

**Essayer** : clique sur « Envoyer ».

**Tags** : bouton, chargement

**Quand** : envoi ou import qui dure plus d'une seconde environ. Pour une action quasi instantanée, un simple changement de libellé suffit.

**Mouvement mesuré** : le texte s'efface, le bouton s'aplatit et s'élargit en barre (0,25 s, hauteur 48 vers 7, largeur presque doublée). La barre se remplit en vert, puis redevient un bouton vert « Envoyé » (0,25 s).

```html
<div class="fx-progress">
  <button class="fx-progress__btn fx-focus" type="button">
    <span class="fx-progress__fill"></span><span class="fx-progress__label">Envoyer</span>
  </button>
  <span class="fx-sr" role="status"></span>
</div>
```

```css
.fx-progress { position: relative; display: grid; place-items: center; width: min(260px, 100%); height: 52px; } /* hauteur réservée */
.fx-progress__btn { position: relative; width: 142px; height: 52px; padding: 0; border: 0; border-radius: 99px; overflow: hidden; background: var(--fx-paper); color: var(--fx-ink); font: inherit; font-weight: 600; cursor: pointer; transition: width .3s var(--fx-out), height .3s var(--fx-out), background .25s; }
.fx-progress__label { position: relative; transition: opacity .12s; }
.fx-progress__fill { position: absolute; inset: 0; background: var(--fx-success); transform: scaleX(var(--fx-p, 0)); transform-origin: left; transition: transform .25s ease-out; opacity: 0; }
.fx-progress[data-state="pending"] .fx-progress__btn { width: 100%; height: 8px; background: var(--fx-track); cursor: progress; }
.fx-progress[data-state="pending"] .fx-progress__label { opacity: 0; }
.fx-progress[data-state="pending"] .fx-progress__fill { opacity: 1; }
.fx-progress[data-state="success"] .fx-progress__btn { background: var(--fx-success); }
.fx-progress[data-state="error"] .fx-progress__btn { background: var(--fx-danger-bg); color: var(--fx-danger); }
@media (prefers-reduced-motion: reduce) { .fx-progress * { transition: none !important; } }
```

```js
// task(report) renvoie une promesse ; report(0..1) transmet la progression réelle.
function initProgress(el, task, text = { pending: 'Envoi en cours', success: 'Envoyé', error: 'Réessayer' }) {
  const btn = el.querySelector('button'), label = el.querySelector('.fx-progress__label'), status = el.querySelector('[role=status]');
  const wait = ms => new Promise(r => setTimeout(r, fxReduced() ? 0 : ms));
  const report = p => el.style.setProperty('--fx-p', Math.min(1, Math.max(0, p)));
  btn.addEventListener('click', async () => {
    if (el.dataset.state === 'pending' || el.dataset.state === 'success') return; // pas de double envoi
    report(0);
    el.dataset.state = 'pending';
    btn.setAttribute('aria-disabled', 'true'); // et non disabled, qui ferait perdre le focus
    status.textContent = text.pending;
    try {
      await Promise.all([task(report), wait(350)]);
      report(1);
      await wait(280);
      label.textContent = status.textContent = text.success;
      el.dataset.state = 'success';
    } catch (err) {
      label.textContent = text.error;
      status.textContent = "Échec de l'envoi";
      el.dataset.state = 'error';
      btn.removeAttribute('aria-disabled');
      el.dispatchEvent(new CustomEvent('fx:error', { bubbles: true, detail: err }));
    }
  });
}
```

```js demo
document.querySelectorAll('.fx-progress').forEach(el => {
  const label = el.querySelector('.fx-progress__label');
  initProgress(el, async report => { for (let i = 1; i <= 10; i++) { await new Promise(r => setTimeout(r, 120)); report(i / 10); } });
  new MutationObserver(() => { if (el.dataset.state === 'success') setTimeout(() => { delete el.dataset.state; label.textContent = 'Envoyer'; el.querySelector('button').removeAttribute('aria-disabled'); }, 2000); }).observe(el, { attributeFilter: ['data-state'] });
});
```

**Pièges** : n'afficher « Envoyé » qu'après la réponse du serveur. `fetch` ne donne pas la progression d'envoi : utiliser `XMLHttpRequest.upload.onprogress`. Sans mesure réelle, avancer doucement jusqu'à 90 % au plus et attendre la réponse, sans inventer un pourcentage chiffré.
