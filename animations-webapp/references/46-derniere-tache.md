# 46. Dernière tâche

**Essayer** : coche la tâche.

**Tags** : liste, ludique

**Quand** : le dernier élément d'une liste disparaît : tâche finie, message archivé, panier vidé. L'écran vide prend sa place en douceur au lieu de remplacer la page d'un coup.

**À dire à Claude** : « empty state qui prend la place du dernier élément ».

**Mouvement mesuré** : la ligne se replie en 200 ms, puis le message monte et apparaît en 220 ms. L'un après l'autre, jamais ensemble, et le cadre garde sa hauteur.

```html
<section class="fx-fini"><h4>À faire</h4>
  <label><input type="checkbox"> Relire la liste de lancement</label>
  <div class="fx-fini__vide" hidden><i aria-hidden="true">✓</i><b>Tout est fait</b><button class="fx-focus" type="button">Revoir la tâche</button></div>
</section>
```

```css
.fx-fini { min-height: 210px; } /* la hauteur ne change pas entre les deux états */
.fx-fini label { overflow: hidden; }
```

```js
async function remplacerParVide(ligne, vide) {
  const h = ligne.offsetHeight;
  await ligne.animate([{ height: `${h}px`, minHeight: `${h}px`, opacity: 1 }, { height: 0, minHeight: 0, opacity: 0 }], { duration: fxMs(200), easing: 'ease-in' }).finished;
  ligne.hidden = true; vide.hidden = false;
  if (!fxReduced()) vide.animate([{ opacity: 0, translate: '0 14px' }, { opacity: 1, translate: '0 0' }], { duration: 220, easing: 'cubic-bezier(.22, 1, .36, 1)' });
  vide.querySelector('button')?.focus({ preventScroll: true });
}
```

```css demo
.fx-fini { width: min(310px, 100%); padding: 16px 18px; border-radius: 18px; background: #15161a; color: #fff; } .fx-fini [hidden] { display: none !important; } .fx-fini h4 { margin: 0 0 10px; font-size: 18px; }
.fx-fini label { display: flex; align-items: center; gap: 12px; min-height: 52px; padding: 0 14px; border-radius: 12px; background: #2a2d35; cursor: pointer; } .fx-fini input { width: 22px; height: 22px; margin: 0; accent-color: #7fe04b; }
.fx-fini__vide { display: grid; justify-items: center; gap: 10px; } .fx-fini__vide i { display: grid; place-items: center; width: 40px; height: 40px; border-radius: 50%; background: #7fe04b; color: #0c2e08; font-style: normal; font-weight: 800; font-size: 20px; } .fx-fini__vide b { font-size: 18px; } .fx-fini button { min-height: 44px; padding: 0 16px; border: 1.5px solid #6b707b; border-radius: 10px; background: none; color: #fff; font: inherit; cursor: pointer; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-fini'), ligne = el.querySelector('label'), vide = el.querySelector('.fx-fini__vide'), coche = el.querySelector('input');
  coche.addEventListener('change', () => { if (coche.checked) setTimeout(() => remplacerParVide(ligne, vide), 260); }); // le temps de voir la coche
  vide.querySelector('button').addEventListener('click', () => { vide.hidden = true; ligne.hidden = false; coche.checked = false; coche.focus(); });
})();
```

**Pièges** : proposer une suite dans l'écran vide : revoir, créer, revenir. Une liste vide au tout premier lancement demande autre chose : un exemple (REGLE-19). Si la case a été cochée par erreur, le retour doit être immédiat (REGLE-15).
