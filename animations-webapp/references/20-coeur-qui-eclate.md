# 20. Cœur qui éclate

**Essayer** : clique sur le cœur, puis encore une fois.

**Tags** : bouton, ludique

**Quand** : j'aime, favori, réaction, avec un compteur. Plus vif et plus court qu'ANIM-10, qui remplit le cœur comme un liquide : choisir l'un ou l'autre, pas les deux.

**Mouvement mesuré** : le cœur se contracte à l'appui, grossit d'un coup en se colorant, puis un anneau et des points s'écartent. Le compteur change au même instant. Tout est fini en 0,5 s. La vidéo ajoute une petite vibration sur téléphone.

```html
<button class="fx-pop fx-focus" type="button" aria-pressed="false" aria-label="J'aime">
  <span class="fx-pop__rond"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5S3.5 15.3 3.5 9.3A4.7 4.7 0 0 1 12 6.6a4.7 4.7 0 0 1 8.5 2.7c0 6-8.5 11.2-8.5 11.2z"/></svg></span>
  <span class="fx-pop__nb">2184</span>
</button>
```

```css
.fx-pop { display: flex; align-items: center; gap: 12px; padding: 8px; border: 0; border-radius: 40px; background: none; color: #fff; font: inherit; font-size: 20px; font-weight: 600; font-variant-numeric: tabular-nums; cursor: pointer; }
.fx-pop__rond { position: relative; display: grid; place-items: center; width: 68px; height: 68px; border-radius: 50%; background: #ffffff26; }
.fx-pop svg { width: 38px; fill: transparent; stroke: #fff; stroke-width: 1.8; stroke-linejoin: round; transition: fill .08s, stroke .08s, scale .12s; }
.fx-pop:active svg { scale: .8; }
.fx-pop[aria-pressed=true] svg { fill: #ff2d55; stroke: #ff2d55; }
.fx-pop__rond i { position: absolute; left: 50%; top: 50%; width: 6px; height: 6px; margin: -3px; border-radius: 50%; background: #ff2d55; pointer-events: none; }
.fx-pop__rond i.is-ring { inset: 0; width: auto; height: auto; margin: 0; background: none; border: 2px solid #fff; }
.fx-pop__nb { display: inline-block; }
```

```js
function initPop(root = document) {
  root.querySelectorAll('.fx-pop').forEach(btn => {
    const rond = btn.querySelector('.fx-pop__rond'), nb = btn.querySelector('.fx-pop__nb');
    const jeter = (classe, images, options) => { const i = document.createElement('i'); i.className = classe; rond.append(i); i.animate(images, { fill: 'both', ...options }).onfinish = () => i.remove(); };
    btn.addEventListener('click', () => {
      const actif = btn.getAttribute('aria-pressed') !== 'true';
      btn.setAttribute('aria-pressed', actif);
      nb.textContent = +nb.textContent + (actif ? 1 : -1);
      btn.dispatchEvent(new CustomEvent('fx:change', { bubbles: true, detail: { actif } }));
      if (fxReduced()) return;
      nb.animate([{ translate: `0 ${actif ? 10 : -10}px`, opacity: 0 }, { translate: '0', opacity: 1 }], { duration: 180, easing: 'ease-out' });
      if (!actif) return;
      navigator.vibrate?.(12);
      btn.querySelector('svg').animate([{ scale: .8 }, { scale: 1.3, offset: .35 }, { scale: .95, offset: .7 }, { scale: 1 }], { duration: 380, easing: 'ease-out' });
      jeter('is-ring', [{ scale: .6, opacity: .9 }, { scale: 1.5, opacity: 0 }], { duration: 450, easing: 'ease-out' });
      for (let n = 0; n < 8; n++) {
        const a = n * Math.PI / 4 + .3;
        jeter('', [{ translate: '0', scale: 1 }, { translate: `${Math.cos(a) * 52}px ${Math.sin(a) * 52}px`, scale: 0 }], { duration: 450 + n % 3 * 60, easing: 'cubic-bezier(.1, .8, .3, 1)' });
      }
    });
  });
}
```

**Pièges** : changer l'affichage tout de suite et revenir en arrière si le serveur refuse (REGLE-07). Pas d'éclat quand on retire son vote : on ne fête pas un retrait. La vibration ne marche pas sur iPhone.
