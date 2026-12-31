# 113. Appui long

**Essayer** : garde le doigt sur l'image une demi-seconde.

**Tags** : menu, tactile, image

**Quand** : photos, cartes, éléments d'une grille : actions secondaires.

**À dire à Claude** : « press and hold », l'image se rétracte et un menu s'ouvre dessous.

**Mouvement mesuré** : un anneau se remplit en 0,5 s et l'image s'enfonce un peu. Elle rapetisse ensuite vers le haut et le menu sort de son bord bas.

```html
<div class="mi-appui"><button class="mi-appui__image" type="button" aria-haspopup="menu" aria-expanded="false" aria-label="Photo du lac, actions"><svg viewBox="0 0 150 150" aria-hidden="true"><path d="M0 0h150v150H0z" fill="#a9b2ff"/><circle cx="104" cy="44" r="18" fill="#fff"/><path d="M0 84q36-30 75-4t75-10v80H0z" fill="#665fd6"/><path d="M0 112q40-24 78-4t72-8v50H0z" fill="#211c52"/></svg><svg class="anneau" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="20" pathLength="1"/></svg></button><div class="mi-appui__menu" role="menu"><button type="button" role="menuitem">Ajouter à l'album</button><button type="button" role="menuitem">Épingler en haut</button><button type="button" role="menuitem">Masquer</button></div></div>
```

```css
.mi-appui { position: relative; width: 210px; height: 236px; display: grid; justify-items: center; align-content: center; color: #1b1740; }
.mi-appui__image { position: relative; width: 150px; height: 150px; padding: 0; border: 0; border-radius: 26px; background: none; overflow: hidden; cursor: pointer; touch-action: manipulation; -webkit-touch-callout: none; transition: scale .5s, translate .35s var(--fx-out); } .mi-appui__image svg { display: block; pointer-events: none; }
.mi-appui .anneau { position: absolute; inset: 51px; fill: none; stroke: #fff; stroke-width: 5; stroke-linecap: round; rotate: -90deg; opacity: 0; } .mi-appui .anneau circle { stroke-dasharray: 1; stroke-dashoffset: 1; }
.is-appui .mi-appui__image { scale: .93; } .is-appui .anneau { opacity: 1; } .is-appui .anneau circle { stroke-dashoffset: 0; transition: stroke-dashoffset .5s linear; }
.is-ouvert .mi-appui__image { scale: .5; translate: 0 -76px; transition-duration: .35s; }
.mi-appui__menu { position: absolute; bottom: 0; width: 210px; padding: 5px; border-radius: 18px; background: #fff; box-shadow: 0 12px 28px #1b174030; transform-origin: 50% 0; scale: .5 .2; opacity: 0; visibility: hidden; transition: scale .2s, opacity .12s, visibility 0s .2s; } .is-ouvert .mi-appui__menu { scale: 1; opacity: 1; visibility: visible; transition: scale .35s var(--fx-spring-soft), opacity .15s; }
.mi-appui__menu button { display: block; width: 100%; min-height: 44px; padding: 0 14px; border: 0; border-radius: 13px; background: none; color: inherit; font: inherit; font-weight: 600; text-align: left; cursor: pointer; } .mi-appui__menu button:is(:hover, :focus-visible) { background: #e4e6ff; outline: none; } .mi-appui__image:focus-visible { outline: 3px solid #1b1740; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) { .mi-appui * { transition-duration: .01s !important; } }
```

```js
function initAppui(root = document) {
  root.querySelectorAll('.mi-appui').forEach(el => {
    const image = el.querySelector('.mi-appui__image'), menu = el.querySelector('.mi-appui__menu'), choix = [...menu.children];
    let id, x, y, long = false;
    const ouvrir = clavier => { el.classList.remove('is-appui'); el.classList.add('is-ouvert'); image.setAttribute('aria-expanded', true); if (clavier) choix[0].focus(); };
    const fermer = rendre => { el.classList.remove('is-ouvert'); image.setAttribute('aria-expanded', false); if (rendre) image.focus({ preventScroll: true }); };
    const annuler = () => { clearTimeout(id); el.classList.remove('is-appui'); };
    image.addEventListener('pointerdown', e => {
      if (e.button || el.classList.contains('is-ouvert')) return;
      x = e.clientX; y = e.clientY; long = false; el.classList.add('is-appui');
      id = setTimeout(() => { long = true; navigator.vibrate?.(10); ouvrir(); }, 500);
    });
    image.addEventListener('pointermove', e => { if (Math.hypot(e.clientX - x, e.clientY - y) > 10) annuler(); }); // on fait défiler, on n'appuie pas
    for (const t of ['pointerup', 'pointercancel', 'pointerleave']) image.addEventListener(t, annuler);
    image.addEventListener('contextmenu', e => { e.preventDefault(); annuler(); ouvrir(); });
    image.addEventListener('click', e => { if (long) { long = false; return; } if (el.classList.contains('is-ouvert')) fermer(); else if (!e.detail) ouvrir(true); }); // au clavier, Entrée ouvre
    menu.addEventListener('click', e => { const b = e.target.closest('button'); if (b) { fxAction(el, { choix: b.textContent }); fermer(true); } });
    menu.addEventListener('keydown', e => { const d = { ArrowDown: 1, ArrowUp: -1 }[e.key]; if (d) { e.preventDefault(); choix[(choix.indexOf(document.activeElement) + d + choix.length) % choix.length].focus(); } });
    el.addEventListener('keydown', e => { if (e.key === 'Escape') fermer(true); });
    document.addEventListener('pointerdown', e => { if (!el.contains(e.target)) fermer(); });
  });
}
```

```css demo
.stage { background: #d6dcff; }
```

**Pièges** : personne ne devine un appui long : ces actions doivent aussi exister ailleurs, par un bouton « … » par exemple. Un simple toucher garde son rôle habituel.
