# 21. Bouton qui devient l'écran

**Essayer** : clique sur « Voir le bien », puis sur « Retour ».

**Tags** : bouton, navigation

**Quand** : passage à une étape forte depuis un bouton principal : ouvrir une fiche, démarrer un parcours. Une fois par écran au maximum.

**Mouvement mesuré** : le texte du bouton s'efface, le bouton s'étire jusqu'à couvrir l'écran en 0,3 s environ, puis sa couleur se dissipe en 0,2 s et laisse voir la page suivante.

```html
<div class="fx-grow">
  <section class="fx-grow__a"><b>Maison Citron</b><span>3 chambres, terrasse, vue mer</span><button class="fx-grow__ouvrir fx-focus" type="button">Voir le bien</button></section>
  <section class="fx-grow__b" inert><button class="fx-grow__retour fx-focus" type="button">Retour</button><b>Chambre principale</b><span>18 m², balcon plein sud</span></section>
</div>
```

```css
.fx-grow { position: relative; width: min(290px, 100%); height: 240px; overflow: hidden; border-radius: 22px; background: #f6f2e9; color: #1d1a16; }
.fx-grow section { position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: flex-end; gap: 6px; padding: 18px; }
.fx-grow b { font-size: 20px; }
.fx-grow span { font-size: 14px; }
.fx-grow button { border: 0; font: inherit; font-weight: 600; cursor: pointer; }
.fx-grow__ouvrir { height: 48px; margin-top: 10px; border-radius: 24px; background: #b8392c; color: #fff; }
.fx-grow__b { visibility: hidden; background: #efe4cf; }
.fx-grow__b.is-in { visibility: visible; }
.fx-grow .fx-grow__retour { position: absolute; left: 14px; top: 14px; min-height: 40px; padding: 0 16px; border-radius: 20px; background: #fff; color: inherit; }
.fx-grow__voile { position: absolute; pointer-events: none; }
```

```js
function initGrow(root = document) {
  root.querySelectorAll('.fx-grow').forEach(el => {
    const a = el.querySelector('.fx-grow__a'), b = el.querySelector('.fx-grow__b'), ouvrir = el.querySelector('.fx-grow__ouvrir'), retour = el.querySelector('.fx-grow__retour');
    let occupe = false;
    const aller = async versB => {
      if (occupe) return;
      occupe = true;
      const c = el.getBoundingClientRect(), r = ouvrir.getBoundingClientRect(), s = getComputedStyle(ouvrir);
      const petit = { left: r.left - c.left + 'px', top: r.top - c.top + 'px', width: r.width + 'px', height: r.height + 'px', borderRadius: s.borderRadius };
      const grand = { left: '0px', top: '0px', width: c.width + 'px', height: c.height + 'px', borderRadius: '0px' };
      const voile = Object.assign(document.createElement('div'), { className: 'fx-grow__voile' });
      voile.style.background = s.backgroundColor;
      el.append(voile);
      const jouer = (images, duration, easing) => voile.animate(images, { duration: fxMs(duration), easing, fill: 'forwards' }).finished;
      if (versB) await jouer([petit, grand], 340, 'cubic-bezier(.5, 0, .1, 1)');
      else await jouer([{ ...grand, opacity: 0 }, { ...grand, opacity: 1 }], 100, 'linear');
      b.classList.toggle('is-in', versB); b.inert = !versB; a.inert = versB;
      if (versB) await jouer([{ opacity: 1 }, { opacity: 0 }], 220, 'ease-out');
      else await jouer([grand, petit], 240, 'cubic-bezier(.22, 1, .36, 1)');
      voile.remove();
      (versB ? retour : ouvrir).focus({ preventScroll: true });
      occupe = false;
    };
    ouvrir.addEventListener('click', () => aller(true));
    retour.addEventListener('click', () => aller(false));
  });
}
```

**Pièges** : charger la page suivante dès l'appui, pas à la fin du mouvement. Dans une vraie application, mettre aussi à jour l'adresse pour que le bouton retour du navigateur fonctionne.
