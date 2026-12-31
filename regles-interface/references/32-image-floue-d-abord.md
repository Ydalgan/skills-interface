# 32. Image floue d'abord

**Essayer** : recharge l'image.

**Tags** : performance, image, chargement

**Quand** : photos de produits, galerie, couverture d'article, sur une connexion moyenne.

**À dire à Claude** : « blur placeholder sur les images ».

**Règle** : une minuscule version de l'image, 24 px de large et moins d'un kilo-octet, est écrite dans la page et affichée floue. La vraie image apparaît par-dessus en fondu. Il y a toujours quelque chose à voir, et la place est réservée.

```html
<figure class="fx-floue"><img alt="Montagnes au coucher du soleil" width="600" height="400"></figure>
```

```css
.fx-floue { position: relative; overflow: hidden; margin: 0; aspect-ratio: var(--format, 3 / 2); background: #cfd4dc; }
.fx-floue::before { content: ""; position: absolute; inset: -20px; background: var(--mini) center / cover; filter: blur(12px); }
.fx-floue img { position: relative; display: block; width: 100%; height: 100%; object-fit: cover; opacity: 0; transition: opacity .35s ease-out; }
.fx-floue.est-nette img { opacity: 1; }
@media (prefers-reduced-motion: reduce) { .fx-floue img { transition: none; } }
```

```js
// À l'ajout d'une photo : fabriquer la miniature et l'enregistrer avec elle.
function miniature(source, large = 24) {
  const l = source.naturalWidth || source.width, h = source.naturalHeight || source.height, c = document.createElement('canvas');
  c.width = large; c.height = Math.max(1, Math.round(large * h / l));
  c.getContext('2d').drawImage(source, 0, 0, c.width, c.height);
  return c.toDataURL('image/jpeg', .6);
}
// À l'affichage : cadre.style.setProperty('--mini', `url(${miniature})`), puis img.src.
function initFloues(root = document) {
  root.querySelectorAll('.fx-floue img').forEach(img => {
    const nette = () => { if (img.currentSrc || img.src) img.parentElement.classList.add('est-nette'); };
    img.addEventListener('load', nette);
    if (img.complete && img.naturalWidth) nette();
  });
}
```

```css demo
.fx-floue { width: min(300px, 100%); border-radius: 16px; } .demo-recharge { min-height: 44px; padding: 0 18px; border: 0; border-radius: 10px; background: #fff; color: #16181d; font: inherit; font-weight: 600; cursor: pointer; }
```

```js demo
(() => {
  const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = 600; c.height = 400;
  const ciel = g.createLinearGradient(0, 0, 0, 300); ciel.addColorStop(0, '#f39a63'); ciel.addColorStop(1, '#fbd9a0'); g.fillStyle = ciel; g.fillRect(0, 0, 600, 400);
  g.fillStyle = '#fff3cf'; g.beginPath(); g.arc(420, 120, 38, 0, 7); g.fill();
  [['#7d5a9c', [0, 260, 110, 150, 210, 250, 330, 110, 450, 250, 540, 180, 600, 240]], ['#4a3b7c', [0, 330, 90, 250, 200, 340, 300, 230, 420, 330, 520, 260, 600, 320]], ['#231f47', [0, 380, 160, 320, 320, 370, 470, 315, 600, 370]]].forEach(([k, p]) => { g.fillStyle = k; g.beginPath(); g.moveTo(0, 400); for (let i = 0; i < p.length; i += 2) g.lineTo(p[i], p[i + 1]); g.lineTo(600, 400); g.fill(); });
  const cadre = document.querySelector('.fx-floue'), img = cadre.querySelector('img'), photo = c.toDataURL('image/jpeg', .9);
  cadre.style.setProperty('--mini', `url(${miniature(c)})`);
  const charger = () => { cadre.classList.remove('est-nette'); img.removeAttribute('src'); setTimeout(() => { img.src = photo; }, 1500); };
  const b = Object.assign(document.createElement('button'), { className: 'demo-recharge', textContent: 'Recharger l\'image' }); b.onclick = charger; cadre.after(b); charger();
})();
```

**Pièges** : toujours donner `width` et `height`, sinon la page saute quand même. Si l'image échoue, la version floue reste : ajouter un texte ou « Réessayer ». Inutile pour un logo ou une icône. Fabriquer la miniature une fois, à l'envoi, pas à chaque visite.
