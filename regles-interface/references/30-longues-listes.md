# 30. Longues listes

**Essayer** : fais défiler les 10 000 lignes et regarde le compteur.

**Tags** : performance, liste

**Quand** : au-delà de quelques centaines de lignes : clients, produits, historique, journal. Une liste entière dessinée d'un coup bloque la page et mange la mémoire.

**À dire à Claude** : « liste virtualisée : n'affiche que ce qui est à l'écran ».

**Règle** : ne dessiner que les lignes visibles, plus quelques-unes autour. La hauteur totale reste réservée, donc la barre de défilement est juste.

**Plus simple** : jusqu'à mille lignes environ, deux lignes de CSS suffisent sur chaque élément : `content-visibility: auto` et `contain-intrinsic-size: auto 44px`. La recherche dans la page continue alors de marcher.

```html
<div class="demo-boite fx-longue"><p>Lignes dessinées : <b role="status"></b> sur 10 000</p><div class="fx-virtuelle" tabindex="0" role="list" aria-label="Clients"></div></div>
```

```css
.fx-virtuelle { position: relative; overflow-y: auto; overscroll-behavior: contain; contain: strict; }
.fx-virtuelle > * { position: absolute; left: 0; right: 0; top: 0; }
```

```js
// hauteur : celle d'une ligne, fixe. remplir(ligne, rang) écrit le contenu.
function listeVirtuelle(cadre, total, hauteur, remplir, marge = 4) {
  const cale = Object.assign(document.createElement('div'), { style: `height:${total * hauteur}px;width:1px` });
  cale.setAttribute('role', 'presentation');
  const lignes = new Map();
  cadre.replaceChildren(cale);
  const dessiner = () => {
    const debut = Math.max(0, Math.floor(cadre.scrollTop / hauteur) - marge), fin = Math.min(total, Math.ceil((cadre.scrollTop + cadre.clientHeight) / hauteur) + marge);
    const libres = [];
    for (const [i, l] of lignes) if (i < debut || i >= fin) { lignes.delete(i); libres.push(l); }
    for (let i = debut; i < fin; i++) {
      if (lignes.has(i)) continue;
      const l = libres.pop() ?? cadre.appendChild(document.createElement('div')); // une ligne sortie ressert
      l.setAttribute('role', 'listitem'); l.setAttribute('aria-setsize', total); l.setAttribute('aria-posinset', i + 1);
      l.style.cssText = `height:${hauteur}px;transform:translateY(${i * hauteur}px)`;
      remplir(l, i); lignes.set(i, l);
    }
    libres.forEach(l => l.remove());
    return lignes.size;
  };
  cadre.addEventListener('scroll', dessiner, { passive: true });
  new ResizeObserver(dessiner).observe(cadre);
  return dessiner;
}
```

```css demo
.fx-longue { width: min(300px, 100%); } .fx-longue p { margin: 0 0 10px; font-size: 14px; } .fx-virtuelle { height: 190px; border-radius: 10px; background: #f1f3f6; } .fx-virtuelle [role=listitem] { display: flex; align-items: center; padding: 0 14px; border-bottom: 1px solid #dde1e7; }
```

```js demo
(() => {
  const cadre = document.querySelector('.fx-virtuelle'), combien = document.querySelector('.fx-longue b');
  const dessiner = listeVirtuelle(cadre, 10000, 44, (l, i) => { l.textContent = `Client n° ${(i + 1).toLocaleString('fr')}`; });
  const compter = () => { combien.textContent = dessiner(); };
  cadre.addEventListener('scroll', compter, { passive: true }); setTimeout(compter, 50); compter();
})();
```

**Pièges** : la recherche du navigateur (Ctrl F) ne trouve pas une ligne non dessinée : fournir un champ de recherche. Des lignes de hauteurs différentes demandent une bibliothèque (TanStack Virtual). Souvent, un filtre ou une pagination sert mieux que 10 000 lignes.
