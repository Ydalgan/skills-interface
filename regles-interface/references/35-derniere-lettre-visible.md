# 35. Dernière lettre visible

**Essayer** : tape un mot de passe, lettre par lettre.

**Tags** : formulaire, tactile

**Quand** : mot de passe ou code secret tapé sur un petit clavier. On vérifie chaque lettre sans montrer le tout.

**À dire à Claude** : « la dernière lettre du mot de passe reste visible une seconde ».

**Règle** : le caractère que l'on vient de taper reste lisible une seconde, puis devient un point. Un bouton « Afficher » complète pour ceux qui veulent tout relire.

```html
<form class="fx-secret demo-boite" onsubmit="return false">
  <label for="fx-mdp">Mot de passe</label>
  <div><span class="fx-secret__champ"><input id="fx-mdp" type="password" autocomplete="off" autocapitalize="off" spellcheck="false"><span aria-hidden="true"></span></span><button class="fx-focus" type="button" aria-pressed="false">Afficher</button></div>
</form>
```

```css
.fx-secret__champ { position: relative; display: grid; overflow: hidden; border: 1.5px solid #8a909c; border-radius: 10px; }
.fx-secret__champ > * { grid-area: 1 / 1; min-width: 0; height: 48px; margin: 0; padding: 0 12px; border: 0; background: none; color: #16181d; font: 20px/48px ui-monospace, Menlo, Consolas, monospace; letter-spacing: 0; }
.fx-secret__champ:focus-within { border-color: #1f66c1; box-shadow: 0 0 0 1px #1f66c1; } .fx-secret__champ input { outline: 0; }
.fx-secret__champ > span { overflow: hidden; pointer-events: none; white-space: pre; }
.fx-secret__champ.est-montre input { color: transparent; caret-color: #16181d; }
```

```js
// Le vrai champ reste un mot de passe : seule une copie dessinée montre la lettre.
function initSecret(root = document) {
  root.querySelectorAll('.fx-secret').forEach(el => {
    const champ = el.querySelector('input'), cadre = champ.parentElement, copie = cadre.querySelector('span'), bouton = el.querySelector('button');
    const tactile = matchMedia('(pointer: coarse)').matches; // le téléphone le fait déjà lui-même
    let minuterie, avant = 0;
    const cacher = () => { clearTimeout(minuterie); cadre.classList.remove('est-montre'); copie.textContent = ''; };
    champ.addEventListener('input', e => {
      const n = champ.value.length, fin = champ.selectionStart === n;
      cacher();
      if (!tactile && champ.type === 'password' && n === avant + 1 && fin && e.inputType === 'insertText' && champ.scrollWidth <= champ.clientWidth) {
        copie.textContent = '•'.repeat(n - 1) + champ.value.at(-1); cadre.classList.add('est-montre');
        minuterie = setTimeout(cacher, 1000);
      }
      avant = n;
    });
    champ.addEventListener('blur', cacher);
    bouton.addEventListener('click', () => { cacher(); const voir = champ.type === 'password'; champ.type = voir ? 'text' : 'password'; bouton.setAttribute('aria-pressed', voir); bouton.textContent = voir ? 'Masquer' : 'Afficher'; });
  });
}
```

```css demo
.fx-secret { display: grid; gap: 8px; width: min(310px, 100%); } .fx-secret label { font-weight: 600; } .fx-secret > div { display: grid; grid-template-columns: 1fr auto; gap: 8px; } .fx-secret button { padding: 0 12px; border: 0; border-radius: 10px; background: #e4e8ef; color: #16181d; font: inherit; font-size: 14px; font-weight: 600; cursor: pointer; }
```

**Pièges** : iPhone et Android le font déjà dans tout champ `type="password"` : ne surtout pas remplacer ce champ par un champ de texte bricolé, le gestionnaire de mots de passe ne le reconnaîtrait plus. Ne rien montrer après un collage. À éviter sur un écran partagé ou projeté.
