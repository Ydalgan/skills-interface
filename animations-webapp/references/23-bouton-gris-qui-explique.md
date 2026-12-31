# 23. Bouton gris qui explique

**Essayer** : clique d'abord sur le bouton gris, puis choisis une heure.

**Tags** : bouton, erreur, formulaire

**Quand** : une action n'est pas encore possible et l'utilisateur peut y remédier : choisir une date, remplir un champ. Si rien ne la rendra possible, masquer le bouton.

**Mouvement mesuré** : au clic sur le bouton gris, une bulle surgit au-dessus avec la raison et les choix manquants s'entourent l'un après l'autre. Une fois l'heure choisie, la bulle part et le bouton prend le choix dans son libellé.

```html
<form class="fx-why">
  <fieldset><legend>Jeudi, choisis une heure</legend>
    <label><input type="radio" name="heure" value="9 h 30">9 h 30</label><label><input type="radio" name="heure" value="12 h 15">12 h 15</label><label><input type="radio" name="heure" value="17 h 45">17 h 45</label></fieldset>
  <span class="fx-why__bulle" role="status"></span>
  <button class="fx-focus" type="submit" aria-disabled="true" data-why="Choisis d'abord une heure">Réserver</button>
</form>
```

```css
.fx-why { position: relative; display: grid; gap: 50px; width: min(300px, 100%); padding: 18px; border-radius: 18px; background: #f7f7f8; color: #16181d; }
.fx-why fieldset { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 0; padding: 0; border: 0; }
.fx-why legend { margin-bottom: 10px; font-size: 14px; }
.fx-why label { position: relative; padding: 11px 4px; border-radius: 10px; background: #fff; box-shadow: 0 0 0 1px #d5d8de; text-align: center; font-size: 14px; font-weight: 600; cursor: pointer; }
.fx-why input { position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: pointer; }
.fx-why label:has(:checked) { background: #4a3fd0; color: #fff; }
.fx-why label:has(:focus-visible) { outline: 3px solid var(--fx-focus); outline-offset: 2px; }
.fx-why__bulle { position: absolute; left: 50%; bottom: 76px; padding: 8px 14px; border-radius: 9px; background: #16181d; color: #fff; font-size: 14px; white-space: nowrap; translate: -50% 0; transform-origin: 50% 130%; opacity: 0; scale: .7; transition: opacity .12s, scale .12s; }
.fx-why__bulle::after { content: ""; position: absolute; left: calc(50% - 5px); bottom: -4px; width: 10px; height: 10px; background: inherit; rotate: 45deg; }
.fx-why.is-why .fx-why__bulle { opacity: 1; scale: 1; transition: opacity .12s, scale .35s var(--fx-spring); }
.fx-why button { height: 48px; border: 0; border-radius: 24px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; transition: background .2s, color .2s; }
.fx-why button[aria-disabled=true] { background: #dcdee3; color: #5d626d; }
@media (prefers-reduced-motion: reduce) { .fx-why * { transition: none !important; } }
```

```js
function initWhy(root = document) {
  root.querySelectorAll('.fx-why').forEach(form => {
    const btn = form.querySelector('[type=submit]'), bulle = form.querySelector('.fx-why__bulle'), libelle = btn.textContent;
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (btn.getAttribute('aria-disabled') !== 'true') return form.dispatchEvent(new CustomEvent('fx:confirm', { bubbles: true, detail: new FormData(form) }));
      bulle.textContent = btn.dataset.why;
      form.classList.add('is-why');
      form.querySelectorAll('fieldset label').forEach((l, i) => l.animate([{}, { boxShadow: '0 0 0 3px #6d62f0' }, {}], { duration: fxReduced() ? 1200 : 600, delay: fxMs(i * 90) }));
    });
    form.addEventListener('change', () => {
      form.classList.remove('is-why'); bulle.textContent = '';
      btn.setAttribute('aria-disabled', 'false');
      btn.textContent = `${libelle} à ${form.querySelector(':checked').value}`;
    });
  });
}
```

**Pièges** : `aria-disabled` et non `disabled` : un bouton vraiment désactivé ne reçoit ni clic ni focus, donc ne peut rien expliquer. Le serveur vérifie quand même que le choix est présent.
