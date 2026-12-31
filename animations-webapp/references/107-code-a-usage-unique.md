# 107. Code à usage unique

**Essayer** : tape quatre chiffres.

**Tags** : formulaire, confirmation

**Quand** : code de connexion, code d'accès, code reçu par SMS ou e-mail.

**À dire à Claude** : « one-time code », le cadre avance de case en case, puis les cases fusionnent.

**Mouvement mesuré** : le cadre glisse vers la case suivante en 0,2 s et chaque chiffre tombe en place. Au dernier, les cases se rejoignent en une pastille « Vérifié ».

```html
<div class="mi-code"><input type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="4" aria-label="Code à 4 chiffres"><div aria-hidden="true"><i></i><i></i><i></i><i></i><b></b></div><p role="status"></p></div>
```

```css
.mi-code { position: relative; width: 248px; height: 64px; color: #42100a; } .mi-code input { position: absolute; inset: 0; z-index: 1; width: 100%; border: 0; opacity: 0; font-size: 16px; cursor: text; }
.mi-code div { position: absolute; inset: 0; display: flex; gap: 8px; transition: gap .3s var(--fx-out), scale .3s var(--fx-out), opacity .15s .15s; } .mi-code i { display: grid; place-items: center; flex: 1; border-radius: 14px; background: #fff; font: 700 26px/1 system-ui, sans-serif; transition: border-radius .2s; } .mi-code i span { animation: mi-tombe .25s var(--fx-out); }
.mi-code b { position: absolute; inset: 0 auto 0 0; width: 56px; border: 3px solid #e2442c; border-radius: 14px; translate: calc(var(--n, 0) * 64px); opacity: 0; transition: translate .22s var(--fx-out), opacity .15s; } .mi-code:focus-within b { opacity: 1; }
.mi-code p { position: absolute; inset: 6px 44px; display: grid; place-items: center; margin: 0; border-radius: 99px; background: #d63a22; color: #fff; font-size: 18px; font-weight: 700; scale: .5; opacity: 0; pointer-events: none; }
.mi-code.is-ok div { gap: 0; scale: .8; opacity: 0; } .mi-code.is-ok i { border-radius: 0; } .mi-code.is-ok p { scale: 1; opacity: 1; transition: scale .4s var(--fx-spring) .18s, opacity .15s .18s; }
.mi-code.is-non { animation: mi-non .35s; }
@keyframes mi-tombe { from { translate: 0 -14px; opacity: 0; } } @keyframes mi-non { 20%, 60% { translate: -7px; } 40%, 80% { translate: 7px; } }
@media (prefers-reduced-motion: reduce) { .mi-code, .mi-code * { transition: none !important; animation: none !important; } }
```

```js
// L'application vérifie avec e.detail.waitUntil(promesse) : true si le code est bon.
function initCode(root = document) {
  root.querySelectorAll('.mi-code').forEach(code => {
    const saisie = code.querySelector('input'), cases = [...code.querySelectorAll('i')], message = code.querySelector('p');
    const dessiner = () => {
      cases.forEach((c, i) => { const v = saisie.value[i] ?? ''; if (c.textContent !== v) c.innerHTML = v && `<span>${v}</span>`; });
      code.style.setProperty('--n', Math.min(saisie.value.length, cases.length - 1));
    };
    saisie.addEventListener('input', async () => {
      saisie.value = saisie.value.replace(/\D/g, '').slice(0, cases.length); dessiner();
      if (saisie.value.length < cases.length) return;
      if (await fxAction(code, { code: saisie.value })) { message.textContent = '✓ Vérifié'; code.classList.add('is-ok'); saisie.disabled = true; return; }
      code.classList.add('is-non'); code.addEventListener('animationend', () => code.classList.remove('is-non'), { once: true });
      saisie.value = ''; dessiner();
    });
    dessiner();
  });
}
```

```html demo
<button class="replay" type="button" style="border-color:#42100a;color:#42100a;margin-top:14px">Recommencer</button>
```

```css demo
.stage { background: #ffd0c8; }
```

```js demo
(() => { const c = document.querySelector('.mi-code'), i = c.querySelector('input'); c.addEventListener('fx:action', e => e.detail.waitUntil(new Promise(r => setTimeout(r, 350, true)))); document.querySelector('.stage > .replay').addEventListener('click', () => { c.classList.remove('is-ok'); i.disabled = false; i.value = ''; i.dispatchEvent(new Event('input')); i.focus(); }); })();
```

**Pièges** : un seul vrai champ sous les cases : le remplissage automatique du SMS et le collage marchent. Quatre champs séparés les cassent.
