# 33. Images à la bonne taille

**Essayer** : change d'écran et compare le poids des deux images.

**Tags** : performance, image

**Quand** : tout site avec des photos. Un téléphone n'a pas à charger une image faite pour un ordinateur.

**À dire à Claude** : « images en AVIF ou WebP, avec srcset et la bonne taille par écran ».

**Règle** : préparer chaque photo en trois ou quatre largeurs et en format moderne ; le navigateur prend la plus petite qui suffit. Charger plus tard celles du bas de page (`loading="lazy"`), et en priorité la grande image du haut.

```html
<div class="demo-boite fx-poids">
  <div role="group" aria-label="Écran"><button type="button" data-large="400" aria-pressed="true">Téléphone</button><button type="button" data-large="1200" aria-pressed="false">Ordinateur</button></div>
  <p><span>Image unique, 2000 px</span><b></b><i></i></p><p><span></span><b></b><i></i></p>
  <strong role="status">Calcul…</strong>
</div>
```

```css
img { max-width: 100%; height: auto; }
```

```js
// Écrit la balise complète. Fichiers attendus : nom-400.avif, nom-400.webp, nom-800.avif…
function balisePhoto({ nom, alt, l, h, largeurs = [400, 800, 1200, 2000], tailles = '(max-width: 700px) 100vw, 50vw', enHaut = false }) {
  const serie = ext => largeurs.map(x => `${nom}-${x}.${ext} ${x}w`).join(', '), t = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;');
  return `<picture>
  <source type="image/avif" srcset="${serie('avif')}" sizes="${tailles}">
  <img src="${nom}-800.webp" srcset="${serie('webp')}" sizes="${tailles}" width="${l}" height="${h}" alt="${t(alt)}" ${enHaut ? 'fetchpriority="high"' : 'loading="lazy" decoding="async"'}>
</picture>`;
}
```

```css demo
.fx-poids { display: grid; gap: 14px; width: min(300px, 100%); } .fx-poids > div { display: grid; grid-template-columns: 1fr 1fr; padding: 4px; border-radius: 12px; background: #e4e8ef; } .fx-poids button { min-height: 44px; border: 0; border-radius: 9px; background: none; color: #16181d; font: inherit; font-weight: 600; cursor: pointer; } .fx-poids button[aria-pressed=true] { background: #16181d; color: #fff; }
.fx-poids p { display: grid; grid-template-columns: 1fr auto; row-gap: 5px; margin: 0; font-size: 14px; } .fx-poids i { grid-column: 1 / -1; width: var(--l, 0); min-width: 4px; height: 8px; border-radius: 9px; background: #b3261e; transition: width .3s cubic-bezier(.22, 1, .36, 1); } .fx-poids p + p i { background: #12703f; }
```

```js demo
(async () => {
  const el = document.querySelector('.fx-poids'), [une, juste] = el.querySelectorAll('p'), c = document.createElement('canvas'), g = c.getContext('2d'); c.width = 2000; c.height = 1300;
  const f = g.createLinearGradient(0, 0, 0, 1300); f.addColorStop(0, '#6fa3c8'); f.addColorStop(.6, '#e9d3ab'); f.addColorStop(1, '#4c6a3e'); g.fillStyle = f; g.fillRect(0, 0, 2000, 1300);
  for (let i = 0; i < 5000; i++) { const y = 700 + Math.random() * 600; g.fillStyle = `hsl(${80 + Math.random() * 50} 40% ${20 + Math.random() * 30}%)`; g.beginPath(); g.ellipse(Math.random() * 2000, y, 3 + y / 60, 2 + y / 160, Math.random() * 3, 0, 7); g.fill(); } // un feuillage, vraiment encodé ci-dessous
  const peser = (large, type) => new Promise(r => { const d = document.createElement('canvas'); d.width = large; d.height = large * .65; d.getContext('2d').drawImage(c, 0, 0, d.width, d.height); d.toBlob(b => r(b), type, .8); });
  const gros = await peser(2000, 'image/jpeg'), ko = b => `${Math.round(b.size / 1024)} Ko`;
  une.querySelector('b').textContent = ko(gros); une.querySelector('i').style.setProperty('--l', '100%');
  const montrer = async b => {
    el.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    let p = await peser(+b.dataset.large, 'image/webp'); if (p.type !== 'image/webp') p = await peser(+b.dataset.large, 'image/jpeg');
    juste.querySelector('span').textContent = `${p.type === 'image/webp' ? 'WebP' : 'JPEG'}, ${b.dataset.large} px`; juste.querySelector('b').textContent = ko(p); juste.querySelector('i').style.setProperty('--l', p.size / gros.size * 100 + '%');
    el.querySelector('strong').textContent = `${Math.round(gros.size / p.size)} fois plus léger`;
  };
  el.querySelectorAll('button').forEach(b => b.addEventListener('click', () => montrer(b))); montrer(el.querySelector('button'));
})();
```

**Pièges** : `sizes` doit dire la vraie largeur affichée, sinon le navigateur choisit trop grand. Ne pas mettre `loading="lazy"` sur l'image du haut : elle arriverait plus tard. Les écrans fins demandent deux fois plus de points : une photo de 400 px de large utilise le fichier de 800. Les poids de l'aperçu sont calculés sur une image d'essai, les tiens seront différents.
