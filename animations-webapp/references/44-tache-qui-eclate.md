# 44. Tâche qui éclate

**Essayer** : coche les tâches.

**Tags** : liste, confirmation, ludique

**Quand** : terminer une tâche, une leçon, un objectif du jour : un petit moment de fête, sans fenêtre ni attente.

**À dire à Claude** : « particle feedback quand une tâche est terminée », ou « checklist » pour la version avec le compte et la barre.

**Mouvement mesuré** : la case se remplit, le texte se barre, et quelques grains partent de la case puis s'effacent en 360 ms. Rien au moment de décocher. En tête de liste, le compte (« 2 sur 3 ») et la barre avancent en même temps, en 0,35 s.

```html
<div class="fx-taches"><header><b>Avant le départ</b><span role="status"></span><i aria-hidden="true"></i></header><label><input type="checkbox"><span>Refaire la page d'accueil</span></label><label><input type="checkbox"><span>Répondre à l'imprimeur</span></label><label><input type="checkbox"><span>Envoyer la facture</span></label></div>
```

```css
/* En-tête facultatif : sans lui, la liste marche pareil */
.fx-taches header { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px; padding: 8px 0 4px; } .fx-taches header i { width: 100%; height: 5px; border-radius: 9px; background: linear-gradient(#7fe04b, #7fe04b) 0 / calc(var(--part, 0) * 100%) 100% no-repeat #3a3d46; transition: background-size .35s ease-out; }
.fx-taches input { appearance: none; position: relative; flex: none; width: 28px; height: 28px; margin: 0; border: 2px solid #8a909c; border-radius: 9px; cursor: pointer; transition: background .12s, border-color .12s; }
.fx-taches input::after { content: ""; position: absolute; left: 8px; top: 3px; width: 6px; height: 12px; border: solid #0c2e08; border-width: 0 3px 3px 0; rotate: 45deg; scale: 0; transition: scale .2s var(--fx-spring); }
.fx-taches input:checked { border-color: #7fe04b; background: #7fe04b; } .fx-taches input:checked::after { scale: 1; }
.fx-taches input:focus-visible { outline: 3px solid #8fb1ff; outline-offset: 3px; }
.fx-taches span { background: linear-gradient(currentColor, currentColor) no-repeat 0 55% / 0 1.5px; transition: background-size .25s ease-out, color .25s; }
.fx-taches input:checked + span { background-size: 100% 1.5px; color: #a4aab6; }
.fx-grain { position: fixed; z-index: 9; width: 7px; height: 7px; margin: -3.5px; border-radius: 50%; pointer-events: none; }
@media (prefers-reduced-motion: reduce) { .fx-taches :is(input, input::after, span, i) { transition: none; } }
```

```js
function eclat(el, couleurs = ['#7fe04b', '#ffd23f', '#ff8a5c', '#8fb1ff'], nombre = 12) {
  if (fxReduced()) return;
  const r = el.getBoundingClientRect();
  for (let i = 0; i < nombre; i++) {
    const g = Object.assign(document.createElement('i'), { className: 'fx-grain' }), angle = (i / nombre) * 2 * Math.PI + Math.random() * .4, loin = 26 + Math.random() * 20;
    g.setAttribute('aria-hidden', 'true');
    g.style.cssText = `left:${r.left + r.width / 2}px;top:${r.top + r.height / 2}px;background:${couleurs[i % couleurs.length]}`;
    document.body.append(g);
    g.animate([{ translate: `${Math.cos(angle) * 12}px ${Math.sin(angle) * 12}px`, scale: 1, opacity: 1 }, { opacity: 1, offset: .6 }, { translate: `${Math.cos(angle) * loin}px ${Math.sin(angle) * loin}px`, scale: .2, opacity: 0 }], { duration: 360, easing: 'cubic-bezier(.15, .8, .4, 1)' }).onfinish = () => g.remove();
  }
}
function initTaches(root = document) {
  root.querySelectorAll('.fx-taches').forEach(t => {
    const cases = [...t.querySelectorAll('input')], compte = t.querySelector('header span'), barre = t.querySelector('header i');
    const compter = () => {
      if (!compte) return;
      const n = cases.filter(c => c.checked).length;
      compte.textContent = n === cases.length ? 'Tout est fait' : `${n} sur ${cases.length}`; barre.style.setProperty('--part', n / cases.length);
    };
    t.addEventListener('change', e => { if (e.target.checked) eclat(e.target); compter(); });
    compter();
  });
}
```

```css demo
.fx-taches { width: min(310px, 100%); padding: 10px 18px; border-radius: 16px; background: #15161a; color: #fff; } .fx-taches label { display: flex; align-items: center; gap: 14px; min-height: 52px; font-size: 17px; cursor: pointer; }
```

**Pièges** : la même fête cent fois par jour devient pénible (REGLE-04) : la réserver aux tâches importantes ou à la dernière de la journée. Purement décoratif : la case cochée et le texte barré portent l'information. Pour un cœur ou un « j'aime », voir ANIM-20.
