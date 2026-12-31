# 39. Compteur qui réagit

**Essayer** : ajoute plusieurs articles à la suite.

**Tags** : texte, graphique

**Quand** : une action change une valeur affichée ailleurs : panier, total, notifications, stock. Un changement sans mouvement, loin du regard, passe inaperçu : c'est la cécité au changement.

**Mouvement** : l'ancien nombre sort vers le haut, le nouveau entre par le bas en 0,25 s, la pastille gonfle un instant et un « +1 » s'envole. Vers le bas quand la valeur diminue.

```html
<div class="fx-panier">
  <p><b>Panier</b><span class="fx-compteur" role="status" aria-label="0 article"><span>0</span></span></p>
  <button class="fx-focus" type="button" data-pas="1">Ajouter un burger</button>
  <button class="fx-focus" type="button" data-pas="-1">Retirer</button>
</div>
```

```css
.fx-compteur { position: relative; display: inline-grid; place-items: center; min-width: 32px; height: 32px; padding: 0 9px; border-radius: 99px; background: #c2361b; color: #fff; font-weight: 700; font-variant-numeric: tabular-nums; }
.fx-compteur > * { grid-area: 1 / 1; }
.fx-compteur__plus { position: absolute; bottom: 100%; color: #c2361b; font-size: 14px; pointer-events: none; }
```

```js
function changerCompteur(el, valeur, texte = String(valeur)) {
  const ancien = el.querySelector('span:not([data-sort])'), ecart = valeur - Number(ancien.textContent);
  if (!ecart) return;
  const nouveau = Object.assign(document.createElement('span'), { textContent: valeur });
  el.setAttribute('aria-label', texte);
  el.append(nouveau);
  if (fxReduced()) return ancien.remove();
  const sens = Math.sign(ecart), options = { duration: 250, easing: 'cubic-bezier(.22, 1, .36, 1)' };
  ancien.dataset.sort = '';
  ancien.animate([{ opacity: 1 }, { opacity: 0, translate: `0 ${-14 * sens}px` }], options).onfinish = () => ancien.remove();
  nouveau.animate([{ opacity: 0, translate: `0 ${14 * sens}px` }, { opacity: 1 }], options);
  el.animate([{ scale: 1 }, { scale: 1.22 }, { scale: 1 }], { duration: 280, easing: 'ease-out' });
  el.querySelector('.fx-compteur__plus')?.remove();
  const envol = Object.assign(document.createElement('i'), { className: 'fx-compteur__plus', textContent: (ecart > 0 ? '+' : '−') + Math.abs(ecart) });
  envol.setAttribute('aria-hidden', 'true');
  el.append(envol);
  envol.animate([{ opacity: 1, translate: '0 6px' }, { opacity: 1, translate: '0 -4px', offset: .5 }, { opacity: 0, translate: '0 -14px' }], { duration: 650, easing: 'ease-out' }).onfinish = () => envol.remove();
}
```

```css demo
.fx-panier { display: grid; gap: 8px; width: min(250px, 100%); padding: 18px; border-radius: 18px; background: #fff; color: #16181d; }
.fx-panier p { display: flex; justify-content: space-between; align-items: center; margin: 14px 0 10px; font-size: 20px; }
.fx-panier i { font-style: normal; }
.fx-panier button { min-height: 44px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
.fx-panier button + button { background: #e8ebf0; color: #16181d; }
```

```js demo
(() => {
  let n = 0;
  document.querySelectorAll('.fx-panier button').forEach(b => b.addEventListener('click', () => {
    n = Math.max(0, n + Number(b.dataset.pas));
    changerCompteur(document.querySelector('.fx-compteur'), n, `${n} article${n > 1 ? 's' : ''}`);
  }));
})();
```

**Pièges** : seulement pour un changement que l'utilisateur vient de provoquer. Une valeur qui bouge toute seule chaque seconde (cours, capteur) ne doit pas sauter à chaque fois. Le nom accessible porte la phrase entière, pas le chiffre seul.
