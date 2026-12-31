# 40. Thème qui s'ouvre en cercle

**Essayer** : touche la lune, puis le soleil.

**Tags** : couleur, bouton

**Quand** : bouton clair / sombre, changement de couleur de marque ou d'ambiance. Le nouveau thème part de l'endroit touché, au lieu de clignoter partout d'un coup.

**À dire à Claude** : « theme switching, révèle le nouveau thème en cercle depuis le bouton ».

**Mouvement mesuré** : un cercle centré sur le bouton s'agrandit jusqu'au coin le plus éloigné en 0,55 s. L'ancien thème reste immobile dessous.

```html
<section class="fx-theme" data-theme="clair">
  <header><b>Apparence</b><button class="fx-focus" type="button" aria-label="Thème sombre" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="lune" d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5z"/><path class="soleil" d="M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/></svg></button></header>
  <p>Pour tous tes appareils.</p>
  <div><span><b>Densité</b>Confortable</span><span><b>Accent</b>Bleu</span></div>
</section>
```

```css
.fx-theme { --fond: #f4f4f2; --carte: #fff; --texte: #15161a; --doux: #5a5f69; background: var(--fond); color: var(--texte); }
.fx-theme[data-theme=sombre] { --fond: #15161a; --carte: #26282f; --texte: #f4f4f2; --doux: #b4b9c4; }
::view-transition-old(root), ::view-transition-new(root), ::view-transition-group(fx-theme), ::view-transition-old(fx-theme), ::view-transition-new(fx-theme) { animation: none; mix-blend-mode: normal; }
```

```js
// appliquer change le thème (une classe, un attribut). cible : la page entière par défaut.
async function changerTheme(bouton, appliquer, cible = document.documentElement) {
  if (!document.startViewTransition || fxReduced()) return appliquer();
  const page = cible === document.documentElement, b = bouton.getBoundingClientRect();
  const c = page ? { left: 0, top: 0, width: innerWidth, height: innerHeight } : cible.getBoundingClientRect();
  const x = b.left + b.width / 2 - c.left, y = b.top + b.height / 2 - c.top;
  const rayon = Math.hypot(Math.max(x, c.width - x), Math.max(y, c.height - y));
  cible.style.viewTransitionName = 'fx-theme';
  const passage = document.startViewTransition(appliquer);
  try {
    await passage.ready;
    document.documentElement.animate({ clipPath: [`circle(0 at ${x}px ${y}px)`, `circle(${rayon}px at ${x}px ${y}px)`] }, { duration: 550, easing: 'ease-in-out', fill: 'both', pseudoElement: '::view-transition-new(fx-theme)' });
  } catch { /* page cachée ou nouveau clic : le thème est déjà changé */ }
  await passage.finished.catch(() => {});
  cible.style.viewTransitionName = '';
}
```

```css demo
.fx-theme { width: min(320px, 100%); padding: 16px 18px 18px; border-radius: 18px; }
.fx-theme header { display: flex; justify-content: space-between; align-items: center; font-size: 20px; } .fx-theme p { margin: 0 0 16px; color: var(--doux); }
.fx-theme button { width: 48px; height: 48px; margin-right: -8px; border: 0; border-radius: 50%; background: var(--carte); color: inherit; cursor: pointer; } .fx-theme svg { width: 24px; vertical-align: middle; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; }
.fx-theme[data-theme=clair] .soleil, .fx-theme[data-theme=sombre] .lune { display: none; }
.fx-theme > div { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; } .fx-theme span { display: grid; padding: 14px; border-radius: 10px; background: var(--carte); color: var(--doux); font-size: 14px; } .fx-theme span b { color: var(--texte); font-size: 15px; }
```

```js demo
(() => {
  const carte = document.querySelector('.fx-theme'), bouton = carte.querySelector('button');
  bouton.addEventListener('click', () => changerTheme(bouton, () => {
    const sombre = carte.dataset.theme === 'clair';
    carte.dataset.theme = sombre ? 'sombre' : 'clair';
    bouton.setAttribute('aria-pressed', sombre);
  }, carte));
})();
```

**Pièges** : garder le choix sur l'appareil et le poser avant le premier affichage, sinon la page clignote en blanc. Partir du réglage du téléphone (`prefers-color-scheme`) tant que rien n'est choisi. Les navigateurs sans View Transitions changent de thème d'un coup, sans erreur.
