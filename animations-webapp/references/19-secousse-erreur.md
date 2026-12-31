# 19. Secousse d'erreur

**Essayer** : tape 4 chiffres au hasard, puis 1234.

**Tags** : formulaire, erreur

**Quand** : une saisie est refusée tout de suite : code reçu par SMS, code PIN, mot de passe. Pas pour un formulaire long : le message sous le champ suffit.

**Mouvement mesuré** : les cases rougissent, la rangée bouge de quelques pixels à gauche et à droite en s'amortissant, en moins de 0,4 s, puis le message dit ce qui ne va pas et ce qu'il reste comme essais.

```html
<div class="fx-code">
  <label>Entre ton code<span class="fx-code__cases"><input class="fx-code__champ" inputmode="numeric" autocomplete="one-time-code" maxlength="4" pattern="[0-9]*"><i></i><i></i><i></i><i></i></span></label>
  <p role="alert"></p>
</div>
```

```css
.fx-code { padding: 22px 26px; border-radius: 18px; background: #101314; color: #fff; text-align: center; }
.fx-code label { display: grid; gap: 14px; font-weight: 600; }
.fx-code__cases { position: relative; display: flex; justify-content: center; gap: 8px; }
.fx-code__champ { position: absolute; inset: 0; width: 100%; padding: 0; border: 0; opacity: 0; font-size: 16px; cursor: text; }
.fx-code i { display: grid; place-items: center; width: 44px; height: 52px; border: 2px solid #3b4245; border-radius: 10px; font: 600 22px/1 ui-monospace, monospace; transition: border-color .12s, color .12s, background .12s; }
.fx-code__champ:focus ~ i.is-next { border-color: #fff; }
.fx-code.is-error i { border-color: var(--fx-danger); color: var(--fx-danger); background: #ff7f8014; }
.fx-code.is-ok i { border-color: #3ddc84; color: #3ddc84; }
.fx-code p { min-height: 1.4em; margin: 12px 0 0; font-size: 14px; color: var(--fx-danger); }
.fx-code.is-ok p { color: #3ddc84; }
```

```js
// Réutilisable sur n'importe quel champ refusé.
function fxShake(el) {
  if (fxReduced()) return;
  el.animate([0, -8, 7, -5, 3, -1, 0].map(x => ({ transform: `translateX(${x}px)` })), { duration: 380, easing: 'ease-out' });
}
function initCode(root = document) {
  root.querySelectorAll('.fx-code').forEach(el => {
    const champ = el.querySelector('input'), cases = [...el.querySelectorAll('i')], msg = el.querySelector('p');
    const dessiner = () => cases.forEach((c, i) => { c.textContent = champ.value[i] ?? ''; c.classList.toggle('is-next', i === Math.min(champ.value.length, cases.length - 1)); });
    champ.addEventListener('input', async () => {
      champ.value = champ.value.replace(/\D/g, '');
      if (el.classList.contains('is-error')) { el.classList.remove('is-error'); champ.removeAttribute('aria-invalid'); msg.textContent = ''; }
      dessiner();
      if (champ.value.length < cases.length) return;
      champ.readOnly = true;
      try { msg.textContent = (await fxAction(el, { code: champ.value })) ?? ''; el.classList.add('is-ok'); }
      catch (e) {
        el.classList.add('is-error'); champ.setAttribute('aria-invalid', 'true'); msg.textContent = e.message;
        fxShake(el.querySelector('.fx-code__cases'));
        champ.readOnly = false; champ.select();
      }
    });
    dessiner();
  });
}
```

```js demo
document.querySelector('.fx-code').addEventListener('fx:action', e => {
  const el = e.currentTarget, champ = el.querySelector('input');
  e.detail.waitUntil(e.detail.code === '1234' ? Promise.resolve('Code accepté') : Promise.reject(new Error('Ce code ne marche pas.')));
  if (e.detail.code === '1234') setTimeout(() => { el.classList.remove('is-ok'); champ.readOnly = false; champ.value = ''; champ.dispatchEvent(new Event('input')); el.querySelector('p').textContent = ''; }, 2000);
});
```

**Pièges** : le nombre d'essais se compte sur le serveur. Ne jamais secouer sans message : la couleur et le mouvement ne disent pas quoi faire. `pattern` et `inputmode` ouvrent le clavier numérique, `one-time-code` propose le code reçu par SMS.
