# 45. Fichiers en pile

**Essayer** : attrape un des fichiers choisis et dépose-le sur « Archives ».

**Tags** : liste, ludique

**Quand** : déplacer plusieurs fichiers, photos, cartes ou lignes à la fois. On voit ce que l'on transporte, et combien.

**À dire à Claude** : « multi-selection stacking, rassemble la sélection en une pile sous le curseur ».

**Mouvement mesuré** : au début du glissement, les éléments choisis quittent leur place et se rejoignent en éventail sous le curseur, avec un badge du nombre. Le dossier s'entoure quand la pile arrive dessus ; relâchée ailleurs, chacun retourne à sa place.

```html
<div class="fx-pile">
  <div class="fx-pile__grille"><button type="button" aria-pressed="true" style="--c:#7c35e8">FIG<small>maquette</small></button><button type="button" aria-pressed="true" style="--c:#c92f47">PDF<small>devis</small></button><button type="button" aria-pressed="true" style="--c:#5a606d">ZIP<small>photos</small></button><button type="button" aria-pressed="false" style="--c:#2458d6">DOC<small>notes</small></button><button type="button" aria-pressed="false" style="--c:#23704f">XLS<small>budget</small></button><button type="button" aria-pressed="false" style="--c:#9c5412">SVG<small>logo</small></button></div>
  <button class="fx-pile__dossier" type="button"><b>Archives</b><small role="status">12 éléments</small></button>
</div>
```

```css
.fx-pile__grille button { touch-action: none; user-select: none; -webkit-user-select: none; cursor: grab; }
.fx-pile__grille [aria-pressed=true] { box-shadow: 0 0 0 2px #15161a, 0 0 0 4px #8fb1ff; }
.fx-pile__grille .est-prise { visibility: hidden; }
.fx-pile__dossier.est-visee { box-shadow: 0 0 0 3px #8fb1ff; }
.fx-pile__main { position: fixed; inset: 0; z-index: 9; pointer-events: none; }
.fx-pile__main > * { position: absolute; margin: 0; transition: translate .22s var(--fx-out), rotate .22s var(--fx-out), scale .2s, opacity .2s; }
.fx-pile__badge { display: grid; place-items: center; min-width: 26px; height: 26px; border-radius: 99px; background: #2458d6; color: #fff; font-size: 14px; font-weight: 700; }
@media (prefers-reduced-motion: reduce) { .fx-pile__main > * { transition: none; } }
```

```js
function initPile(root = document) {
  root.querySelectorAll('.fx-pile').forEach(pile => {
    const grille = pile.querySelector('.fx-pile__grille'), dossier = pile.querySelector('.fx-pile__dossier'), choisis = () => [...grille.querySelectorAll('[aria-pressed=true]:not([hidden])')];
    let depart = null, main = null, prises = [], glisse = false;
    const ranger = liste => { if (!liste.length) return; liste.forEach(f => { f.hidden = true; f.setAttribute('aria-pressed', 'false'); }); fxAction(pile, { fichiers: liste }); };
    const suivre = e => {
      main.forEach((m, i) => { m.style.translate = `${e.clientX - m.dataset.x - 34 + i * 5}px ${e.clientY - m.dataset.y - 24 - i * 4}px`; m.style.rotate = m.dataset.badge ? '0deg' : `${(i - 1) * 7}deg`; });
      const d = dossier.getBoundingClientRect();
      dossier.classList.toggle('est-visee', e.clientX > d.left && e.clientX < d.right && e.clientY > d.top && e.clientY < d.bottom);
    };
    grille.addEventListener('pointerdown', e => {
      const f = e.target.closest('button');
      if (f && e.button === 0 && !main) { depart = { x: e.clientX, y: e.clientY, f }; f.setPointerCapture(e.pointerId); glisse = false; }
    });
    grille.addEventListener('pointermove', e => {
      if (!depart) return;
      if (!main) {
        if (Math.hypot(e.clientX - depart.x, e.clientY - depart.y) < 6) return;
        if (depart.f.getAttribute('aria-pressed') !== 'true') { choisis().forEach(f => f.setAttribute('aria-pressed', 'false')); depart.f.setAttribute('aria-pressed', 'true'); }
        glisse = true; prises = choisis();
        const calque = Object.assign(document.createElement('div'), { className: 'fx-pile__main' });
        main = [...prises.filter(f => f !== depart.f), depart.f].map(f => { // le fichier attrapé reste au-dessus
          const r = f.getBoundingClientRect(), m = f.cloneNode(true);
          m.style.cssText += `;left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px`;
          m.dataset.x = r.left; m.dataset.y = r.top; m.setAttribute('aria-hidden', 'true'); calque.append(m); return m;
        });
        const badge = Object.assign(document.createElement('span'), { className: 'fx-pile__badge', textContent: prises.length });
        badge.dataset.badge = 1; badge.dataset.x = -46; badge.dataset.y = 14; badge.style.cssText = 'left:0;top:0;transition:none'; calque.append(badge); main.push(badge);
        prises.forEach(f => f.classList.add('est-prise'));
        pile.append(calque); calque.offsetWidth; // part de la vraie place
      }
      suivre(e);
    });
    const lacher = e => {
      if (!main) { depart = null; return; }
      const calque = main[0].parentElement, dedans = e.type === 'pointerup' && dossier.classList.contains('est-visee'), liste = prises;
      if (dedans) main.forEach(m => { m.style.scale = '.2'; m.style.opacity = '0'; });
      else main.forEach(m => { m.style.translate = '0 0'; m.style.rotate = '0deg'; if (m.dataset.badge) m.remove(); });
      dossier.classList.remove('est-visee'); depart = null;
      setTimeout(() => { calque.remove(); main = null; liste.forEach(f => f.classList.remove('est-prise')); if (dedans) ranger(liste); }, fxMs(230));
    };
    grille.addEventListener('pointerup', lacher); grille.addEventListener('pointercancel', lacher);
    grille.addEventListener('click', e => { const f = e.target.closest('button'); if (f && !glisse) f.setAttribute('aria-pressed', f.getAttribute('aria-pressed') !== 'true'); glisse = false; });
    dossier.addEventListener('click', () => ranger(choisis())); // même action sans glisser
  });
}
```

```css demo
.fx-pile { width: min(300px, 100%); padding: 14px; border-radius: 18px; background: #15161a; color: #fff; } .fx-pile__grille { display: grid; grid-template-columns: repeat(3, 1fr); grid-auto-rows: 62px; gap: 12px; min-height: 136px; }
.fx-pile button { border: 0; border-radius: 10px; color: #fff; font: inherit; font-weight: 700; } .fx-pile :is(.fx-pile__grille, .fx-pile__main) button { background: var(--c); } .fx-pile button small { display: block; font-size: 13px; font-weight: 500; } .fx-pile button[hidden] { display: none; }
.fx-pile__dossier { display: flex; justify-content: space-between; align-items: center; width: 100%; min-height: 52px; margin-top: 14px; padding: 0 16px; background: #30333b; cursor: pointer; }
```

```js demo
(() => {
  const pile = document.querySelector('.fx-pile'), texte = pile.querySelector('[role=status]'); let n = 12;
  pile.addEventListener('fx:action', e => {
    n += e.detail.fichiers.length; texte.textContent = `${n} éléments`;
    if (!pile.querySelector('.fx-pile__grille button:not([hidden])')) setTimeout(() => { pile.querySelectorAll('.fx-pile__grille button').forEach((f, i) => { f.hidden = false; f.setAttribute('aria-pressed', i < 3); }); }, 900);
  });
})();
```

**Pièges** : au doigt, réserver le glissement à un appui long ou à une poignée, sinon la liste ne défile plus. Au-delà de quatre éléments, n'en dessiner que trois et garder le vrai nombre dans le badge. Toujours une autre façon de faire : ici, toucher le dossier y range la sélection.
