# 07. Répondre tout de suite

**Essayer** : clique sur les deux cœurs, puis coche « Simuler une panne ».

**Tags** : performance, chargement

**Quand** : geste simple, qui réussit presque toujours et s'annule facilement : favori, case cochée, tri, note. C'est le seuil de Doherty : sous 400 ms, on garde le fil.

**Règle** : afficher le résultat au clic, envoyer la demande ensuite, et revenir en arrière avec un message si elle échoue. Dans la vidéo, la version qui attend le serveur met environ 1,4 s à changer ; l'autre change au clic.

**À dire à Claude** : « optimistic update » : l'écran change tout de suite, le serveur suit en arrière-plan.

```html
<div class="fx-vite">
  <div class="demo-duo"><div><b>Attend le serveur</b><button class="fx-vite__btn fx-focus" type="button" aria-pressed="false" data-lent>♥ <span>128</span></button></div><div><b>Répond tout de suite</b><button class="fx-vite__btn fx-focus" type="button" aria-pressed="false">♥ <span>128</span></button></div></div>
  <label><input type="checkbox"> Simuler une panne</label><p role="status"></p>
</div>
```

```css
.fx-vite__btn { min-height: 48px; border: 0; border-radius: 12px; background: #eef0f3; color: #5b616c; font: inherit; font-size: 20px; font-weight: 600; cursor: pointer; }
.fx-vite__btn[aria-pressed=true] { color: #d1183f; }
.fx-vite__btn[aria-busy=true] { opacity: .5; }
```

```css demo
.fx-vite { display: grid; justify-items: center; gap: 10px; width: min(380px, 100%); font-size: 14px; }
.fx-vite .demo-duo > div { min-height: 0; }
.fx-vite p { min-height: 1.4em; margin: 0; font-weight: 600; }
.fx-vite label { min-height: 32px; display: flex; align-items: center; gap: 8px; }
```

```js
// Applique l'effet, attend le serveur, annule si besoin. Un seul envoi à la fois par élément.
async function toutDeSuite(el, { appliquer, annuler, envoyer }) {
  if (el.dataset.envoi) return;
  el.dataset.envoi = '1';
  appliquer();
  try { await envoyer(); } catch (e) { annuler(); throw e; } finally { delete el.dataset.envoi; }
}
```

```js demo
(() => {
  const el = document.querySelector('.fx-vite'), msg = el.querySelector('p'), panne = el.querySelector('input');
  const envoyer = () => { const casse = panne.checked; return new Promise((ok, ko) => setTimeout(casse ? ko : ok, 1400)); };
  el.querySelectorAll('button').forEach(b => b.addEventListener('click', async () => {
    const nb = b.querySelector('span'), avant = b.getAttribute('aria-pressed') === 'true', n = +nb.textContent;
    const poser = (actif, total) => { b.setAttribute('aria-pressed', actif); nb.textContent = total; };
    const appliquer = () => poser(!avant, n + (avant ? -1 : 1)), annuler = () => poser(avant, n);
    msg.textContent = '';
    try {
      if ('lent' in b.dataset) { if (b.ariaBusy === 'true') return; b.ariaBusy = 'true'; try { await envoyer(); appliquer(); } finally { b.ariaBusy = 'false'; } }
      else await toutDeSuite(b, { appliquer, annuler, envoyer });
    } catch { msg.textContent = 'Pas enregistré, réessaie.'; }
  }));
})();
```

**Pièges** : jamais pour un paiement, une suppression définitive ou un envoi de message : attendre la vraie réponse, avec ANIM-17 ou ANIM-06. Si l'attente dépasse une seconde, montrer que ça travaille ; au-delà de dix, montrer l'avancement.
