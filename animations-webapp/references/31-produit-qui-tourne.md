# 31. Produit qui se retourne

**Essayer** : change de parfum avec les flèches.

**Tags** : 3D, image

**Quand** : une gamme dont les variantes ont la même forme : canette, flacon, boîte, pot de peinture. Trois à six variantes.

**Mouvement mesuré** : l'objet bascule et fait un tour complet ; au milieu, quand on ne peut plus lire l'étiquette, elle change, et le fond prend la couleur du nouveau parfum. Environ 1 s.

```html
<div class="fx-spin3d">
  <div class="fx-spin3d__scene"><div class="fx-spin3d__objet"></div></div>
  <div class="fx-spin3d__choix"><button class="fx-focus" type="button" aria-label="Précédent">←</button><span role="status"></span><button class="fx-focus" type="button" aria-label="Suivant">→</button></div>
  <ul hidden><li data-fond="#a9dc7f" data-couleur="#1f7a3d">Melon menthe</li><li data-fond="#f7cf6b" data-couleur="#d3452f">Pamplemousse</li><li data-fond="#bfd4ff" data-couleur="#3c3aa8">Myrtille</li></ul>
</div>
```

```css
.fx-spin3d { display: grid; align-content: end; justify-items: center; gap: 14px; width: min(320px, 100%); height: 250px; padding: 14px; overflow: hidden; border-radius: 20px; color: #16181d; transition: background-color .5s; }
.fx-spin3d__scene { height: 160px; perspective: 700px; }
.fx-spin3d__objet { position: relative; width: 76px; height: 150px; transform-style: preserve-3d; transform: rotateZ(6deg); }
.fx-spin3d__objet i { position: absolute; left: 50%; top: 0; height: 100%; backface-visibility: hidden; background-image: linear-gradient(#0002, #fff5 6%, #0000 12% 90%, #0003), var(--etiquette); background-size: 100% 100%, var(--tour) 100%; background-position: 0 0, var(--x) 0; }
.fx-spin3d__choix { display: flex; align-items: center; gap: 12px; }
.fx-spin3d__choix button { width: 44px; height: 44px; border: 0; border-radius: 50%; background: #fff; color: inherit; font: inherit; font-size: 18px; cursor: pointer; }
.fx-spin3d__choix span { min-width: 130px; padding: 10px 14px; border-radius: 22px; background: #fff; text-align: center; font-weight: 600; }
```

```js
function initSpin3d(root = document) {
  const N = 28, RAYON = 38, TOUR = Math.ceil(2 * Math.PI * RAYON), LARGE = TOUR / N;
  const etiquette = p => `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 150" preserveAspectRatio="none"><rect width="240" height="150" fill="#f7f4ec"/><rect y="118" width="240" height="32" fill="${p.couleur}"/>${[0, 120].map(x => `<circle cx="${x + 60}" cy="52" r="30" fill="${p.couleur}"/><circle cx="${x + 70}" cy="44" r="10" fill="#fff" opacity=".6"/><text x="${x + 60}" y="105" font-family="sans-serif" font-size="17" font-weight="800" text-anchor="middle" fill="${p.couleur}">${p.nom.split(' ')[0].slice(0, 8)}</text>`).join('')}</svg>`)}")`;
  root.querySelectorAll('.fx-spin3d').forEach(el => {
    const objet = el.querySelector('.fx-spin3d__objet'), nom = el.querySelector('[role=status]'), [prec, suiv] = el.querySelectorAll('.fx-spin3d__choix button');
    const produits = [...el.querySelectorAll('li')].map(li => ({ nom: li.textContent, ...li.dataset }));
    objet.style.setProperty('--tour', TOUR + 'px');
    for (let i = 0; i < N; i++) {
      const s = document.createElement('i');
      s.style.cssText = `width:${LARGE + .8}px;margin-left:${-LARGE / 2}px;--x:${-i * LARGE}px;transform:rotateY(${(i - N / 4 + .5) * 360 / N}deg) translateZ(${RAYON}px)`;
      objet.append(s);
    }
    let rang = 0, anim, minuterie;
    const poser = () => { objet.style.setProperty('--etiquette', etiquette(produits[rang])); };
    const aller = pas => {
      rang = (rang + pas + produits.length) % produits.length;
      nom.textContent = produits[rang].nom; el.style.backgroundColor = produits[rang].fond;
      clearTimeout(minuterie); anim?.cancel();
      if (fxReduced()) return poser();
      minuterie = setTimeout(poser, 430);
      anim = objet.animate([
        { transform: 'rotateZ(6deg)' },
        { transform: `translateY(46px) rotateZ(${pas * 38}deg) rotateX(62deg) rotateY(${pas * 200}deg)`, offset: .45 },
        { transform: `rotateZ(6deg) rotateX(0deg) rotateY(${pas * 360}deg)` },
      ], { duration: 1000, easing: 'cubic-bezier(.45, 0, .2, 1)' });
    };
    prec.addEventListener('click', () => aller(-1));
    suiv.addEventListener('click', () => aller(1));
    nom.textContent = produits[0].nom; el.style.backgroundColor = produits[0].fond; poser();
  });
}
```

**Pièges** : ici l'objet est un cylindre dessiné en CSS, bon pour une canette ou un pot. Remplacer `etiquette()` par l'adresse de vraies images d'étiquettes. Pour une autre forme, utiliser un modèle 3D ou une suite de photos en rotation.
