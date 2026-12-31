# 35. Page qui se construit

**Essayer** : clique sur « Rejouer ».

**Tags** : défilement, haut de page

**Quand** : page d'accueil d'un outil, d'un studio ou d'un portfolio, pour raconter que la page se fabrique sous les yeux. Une seule fois, à l'arrivée.

**Mouvement mesuré** : de petits curseurs colorés se déplacent, tracent un cadre de sélection, et le contenu apparaît dedans : titre, texte, image. Plusieurs blocs avancent en même temps, au fil du défilement.

```html
<div class="fx-build">
  <h3 data-bloc>Bonjour, moi c'est Sam</h3>
  <p data-bloc>J'aide les équipes à ranger leurs outils et à gagner du temps.</p>
  <div class="fx-build__image" data-bloc></div>
  <a data-bloc href="#contact">Me contacter</a>
</div>
```

```css
.fx-build { position: relative; display: grid; grid-template-columns: 1fr 92px; align-content: center; gap: 12px 16px; width: min(330px, 100%); height: 240px; padding: 20px; overflow: hidden; border-radius: 18px; background: #121216; color: #fff; }
.fx-build h3 { grid-column: 1 / -1; margin: 0; font-size: 22px; }
.fx-build p { margin: 0; font-size: 14px; }
.fx-build__image { grid-row: 2 / 4; grid-column: 2; border-radius: 10px; background: linear-gradient(160deg, #ff5063, #b3203c); }
.fx-build a { justify-self: start; padding: 10px 16px; border-radius: 8px; background: #fff; color: #16181d; font-size: 14px; font-weight: 600; text-decoration: none; }
.fx-build__cadre { position: absolute; border: 1.5px solid var(--c); background: color-mix(in srgb, var(--c) 14%, transparent); pointer-events: none; }
.fx-build__cadre::before { content: ""; position: absolute; right: -4px; bottom: -4px; width: 6px; height: 6px; border: 1.5px solid var(--c); background: #fff; }
.fx-build__cadre svg { position: absolute; left: 100%; top: 100%; width: 18px; fill: var(--c); stroke: #fff; stroke-width: 1.5; }
```

```js
function initBuild(root = document, couleurs = ['#4aa3ff', '#ff8a3d', '#3ddc84', '#d77bff']) {
  root.querySelectorAll('.fx-build').forEach(el => {
    const blocs = [...el.querySelectorAll('[data-bloc]')];
    el.fxPlay = () => {
      el.querySelectorAll('.fx-build__cadre').forEach(c => c.remove());
      if (fxReduced()) return;
      const o = el.getBoundingClientRect();
      blocs.forEach((b, i) => {
        const r = b.getBoundingClientRect(), x = r.left - o.left - 5, y = r.top - o.top - 5, w = r.width + 10, h = r.height + 10, depart = i * 380;
        const cadre = Object.assign(document.createElement('div'), { className: 'fx-build__cadre' });
        cadre.setAttribute('aria-hidden', 'true');
        cadre.style.setProperty('--c', couleurs[i % couleurs.length]);
        cadre.innerHTML = '<svg viewBox="0 0 18 18"><path d="M2 2l5 13 2.5-5.5L15 7z"/></svg>';
        el.append(cadre);
        b.getAnimations().forEach(a => a.cancel());
        b.animate([{ opacity: 0, clipPath: 'inset(0 100% 0 0)' }, { opacity: 1, clipPath: 'inset(0 0 0 0)' }], { duration: 420, delay: depart + 620, easing: 'steps(12)', fill: 'backwards' });
        cadre.animate([
          { left: `${o.width * (.2 + .2 * i)}px`, top: `${o.height}px`, width: '0px', height: '0px', opacity: 0 },
          { left: `${x}px`, top: `${y}px`, width: '0px', height: '0px', opacity: 1, offset: .3, easing: 'ease-in-out' },
          { left: `${x}px`, top: `${y}px`, width: `${w}px`, height: `${h}px`, opacity: 1, offset: .5 },
          { left: `${x}px`, top: `${y}px`, width: `${w}px`, height: `${h}px`, opacity: 1, offset: .88 },
          { left: `${x}px`, top: `${y}px`, width: `${w}px`, height: `${h}px`, opacity: 0 },
        ], { duration: 1500, delay: depart, fill: 'both' }).onfinish = () => cadre.remove();
      });
    };
    new IntersectionObserver((es, vue) => { if (es.at(-1).isIntersecting) { vue.disconnect(); el.fxPlay(); } }, { threshold: .4 }).observe(el);
  });
}
```

```js demo
(() => {
  const el = document.querySelector('.fx-build'), b = Object.assign(document.createElement('button'), { className: 'replay', type: 'button', textContent: 'Rejouer' });
  el.style.height = '215px'; el.after(b); b.onclick = el.fxPlay;
  el.addEventListener('click', e => e.preventDefault());
})();
```

**Pièges** : le contenu est dans la page dès le départ ; sans JavaScript, tout est visible. Deux secondes et demie au total, pas plus : c'est une mise en scène, elle ne doit pas retarder l'accès au bouton. Ne pas laisser croire que de vrais agents travaillent.
