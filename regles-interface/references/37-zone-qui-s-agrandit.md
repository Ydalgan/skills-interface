# 37. Zone qui s'agrandit

**Essayer** : écris « demain » en visant mal, puis montre les zones.

**Tags** : tactile, bouton, accessibilité

**Quand** : petites touches serrées : clavier, pavé de note, calendrier, icônes d'une barre. L'affichage ne change pas, seule la zone sensible grandit autour du choix le plus probable.

**À dire à Claude** : « clavier prédictif : agrandis la zone tactile de la prochaine touche probable, sans changer l'affichage ».

**Règle** : un toucher entre deux cibles va à la plus probable. Même sans prédiction, un toucher à côté d'un bouton isolé doit compter : une zone d'au moins 44 px autour de chaque icône (REGLE-05).

```html
<div class="fx-clavier"><output aria-label="Texte">dem</output><div class="fx-clavier__touches"></div><label><input type="checkbox"> Montrer les zones</label></div>
```

```css
.fx-clavier__touches { display: grid; gap: 6px; touch-action: manipulation; }
.fx-clavier__touches > div { display: flex; justify-content: center; gap: 4px; }
.fx-clavier__touches button { position: relative; flex: 0 1 28px; height: 40px; padding: 0; border: 0; border-radius: 6px; background: #fff; color: #16181d; font: 500 17px system-ui, sans-serif; cursor: pointer; }
.fx-clavier.est-visible .est-probable::after { content: ""; position: absolute; inset: -9px; z-index: 1; border: 2px solid #ffd23f; border-radius: 12px; pointer-events: none; }
```

```js
// La cible la plus proche du doigt, les probables comptant comme plus proches.
function cibleVisee(x, y, cibles, probables, avantage = 9) {
  let choix = null, mieux = Infinity;
  for (const c of cibles) {
    const r = c.getBoundingClientRect(), dx = Math.max(r.left - x, 0, x - r.right), dy = Math.max(r.top - y, 0, y - r.bottom);
    const dedans = Math.min(x - r.left, r.right - x, y - r.top, r.bottom - y);
    let d = Math.hypot(dx, dy);
    if (!d && dedans > 5) return c; // en plein sur une touche : elle gagne toujours
    if (probables.has(c)) d -= avantage;
    if (d < mieux) { mieux = d; choix = c; }
  }
  return choix;
}
function initClavier(root = document, mots = ['demain', 'demande', 'bonjour', 'merci', 'maison', 'matin', 'rendez', 'samedi']) {
  root.querySelectorAll('.fx-clavier').forEach(el => {
    const zone = el.querySelector('.fx-clavier__touches'), texte = el.querySelector('output');
    zone.innerHTML = ['azertyuiop', 'qsdfghjklm', 'wxcvbn⌫'].map(l => `<div>${[...l].map(t => `<button type="button" data-t="${t}"${t === '⌫' ? ' aria-label="Effacer"' : ''}>${t}</button>`).join('')}</div>`).join('');
    const touches = [...zone.querySelectorAll('button')]; let probables = new Set();
    const prevoir = () => {
      const suite = new Set(mots.filter(m => m.startsWith(texte.value) && m !== texte.value).map(m => m[texte.value.length]));
      probables = new Set(touches.filter(t => suite.has(t.dataset.t)));
      touches.forEach(t => t.classList.toggle('est-probable', probables.has(t)));
    };
    const taper = t => {
      texte.value = t.dataset.t === '⌫' ? texte.value.slice(0, -1) : (texte.value + t.dataset.t).slice(-16);
      t.animate([{ background: '#ffd23f' }, {}], 250); prevoir();
    };
    zone.addEventListener('click', e => { const t = e.detail === 0 ? e.target.closest('button') : cibleVisee(e.clientX, e.clientY, touches, probables); if (t) taper(t); });
    el.querySelector('input').addEventListener('change', e => el.classList.toggle('est-visible', e.target.checked));
    prevoir();
  });
}
```

```css demo
.fx-clavier { display: grid; gap: 12px; width: min(330px, 100%); padding: 12px 8px; border-radius: 18px; background: #16181d; color: #fff; } .fx-clavier output { min-height: 40px; padding: 0 12px; border-radius: 10px; background: #30333b; font-size: 20px; line-height: 40px; } .fx-clavier label { display: flex; justify-content: center; align-items: center; gap: 8px; min-height: 32px; font-size: 14px; } .fx-clavier input { width: 20px; height: 20px; margin: 0; }
```

**Pièges** : l'avantage reste petit : une touche visée en plein doit toujours gagner. Ne pas refaire un clavier dans une application, celui du téléphone le fait déjà ; reprendre l'idée pour un pavé de chiffres ou un calendrier. Ne jamais agrandir la zone d'un bouton qui supprime ou qui paie.
