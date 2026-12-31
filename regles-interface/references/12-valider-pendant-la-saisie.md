# 12. Valider pendant la saisie

**Essayer** : tape un mot de passe et regarde la liste, puis sors du champ e-mail sans le finir.

**Tags** : formulaire, erreur

**Quand** : tout champ qui a une contrainte : mot de passe, e-mail, identifiant déjà pris, date. Découvrir les erreurs seulement après « Valider » est très frustrant.

**Règle** : une exigence se coche dès qu'elle est remplie. Une erreur, elle, attend que l'on quitte le champ, puis disparaît dès la correction. Au clic sur « Valider », aller au premier champ à corriger.

**À dire à Claude** : « input feedback » : les exigences se valident pendant que l'on tape.

```html
<form class="fx-saisie demo-boite" novalidate>
  <label>E-mail<input type="email" name="email" autocomplete="off" required aria-describedby="err-email"></label><p id="err-email" class="fx-saisie__erreur"></p>
  <label>Mot de passe<input type="text" name="mdp" autocomplete="off" required aria-describedby="criteres"></label>
  <ul id="criteres"><li data-critere=".{8,}">8 caractères</li><li data-critere="\d">1 chiffre</li><li data-critere="[^A-Za-zÀ-ÿ0-9\s]">1 symbole</li></ul>
  <button class="fx-focus">Valider</button>
</form>
```

```css
.fx-saisie input { width: 100%; min-height: 40px; padding: 0 12px; border: 1.5px solid #aab0ba; border-radius: 10px; font: inherit; font-size: 16px; font-weight: 400; }
.fx-saisie input[aria-invalid=true] { border-color: #b3261e; }
.fx-saisie__erreur { min-height: 1.4em; margin: 0; color: #b3261e; font-size: 14px; font-weight: 600; }
.fx-saisie li { flex: auto; white-space: nowrap; padding-top: 5px; border-top: 4px solid #c9ced6; transition: border-color .2s; } .fx-saisie li.est-bon { border-color: #1c9a5b; } /* la jauge se remplit */
.fx-saisie li::before { content: "○ "; } .fx-saisie li.est-bon::before { content: "✓ "; }
.fx-saisie li.est-bon { color: #12703f; }
```

```js
function initSaisie(root = document) {
  root.querySelectorAll('.fx-saisie').forEach(form => {
    const email = form.elements.email, mdp = form.elements.mdp, criteres = [...form.querySelectorAll('[data-critere]')];
    const erreur = form.querySelector('.fx-saisie__erreur');
    const juger = () => { // seulement en quittant le champ, ou pour effacer une erreur déjà affichée
      const ok = email.validity.valid;
      email.setAttribute('aria-invalid', !ok);
      erreur.textContent = ok ? '' : email.value ? 'Il manque la fin, ex. : lea@mail.fr' : 'Indique ton e-mail';
      return ok;
    };
    const cocher = () => criteres.map(li => { const ok = new RegExp(li.dataset.critere, 'u').test(mdp.value); li.classList.toggle('est-bon', ok); return ok; }).every(Boolean);
    email.addEventListener('blur', () => { if (email.value) juger(); });
    email.addEventListener('input', () => { if (email.getAttribute('aria-invalid') === 'true') juger(); });
    mdp.addEventListener('input', () => { if (cocher()) mdp.removeAttribute('aria-invalid'); });
    form.addEventListener('submit', e => {
      const bonEmail = juger(), bonMdp = cocher();
      mdp.setAttribute('aria-invalid', !bonMdp);
      if (bonEmail && bonMdp) return;
      e.preventDefault();
      (bonEmail ? mdp : email).focus();
    });
  });
}
```

```css demo
.fx-saisie { display: grid; gap: 4px; width: min(300px, 100%); font-size: 14px; } .fx-saisie label { display: grid; gap: 3px; font-weight: 600; }
.fx-saisie ul { display: flex; gap: 6px; margin: 6px 0 8px; font-size: 12.5px; padding: 0; list-style: none; }
.fx-saisie button { min-height: 44px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
```

```js demo
document.querySelector('.fx-saisie').addEventListener('submit', e => { if (!e.defaultPrevented) { e.preventDefault(); e.submitter.textContent = '✓ Tout est bon'; setTimeout(() => { e.submitter.textContent = 'Valider'; }, 1800); } });
```

**Pièges** : le mot de passe est visible ici pour l'essai ; en vrai, `type="password"` avec un bouton « Afficher ». Le serveur vérifie toujours une deuxième fois. La coche et le texte portent l'information, pas la couleur seule. Pour un refus au clic, voir ANIM-19 et ANIM-23.
