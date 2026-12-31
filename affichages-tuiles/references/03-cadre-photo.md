# 03. Cadre photo

**Essayer** : touche l'image pour changer de photo.

**Tags** : image, tableau de bord

**Quand** : écran de veille, page d'accueil d'un lieu, portfolio, tout écran que l'on regarde plus qu'on ne l'utilise.

**Reconnaître** : la photo occupe tout l'écran et il n'y a plus de tuiles. Les informations sont en bas, en blanc et en traits fins, sur un voile sombre qui monte du bord. Deux ou trois informations, pas plus.

**Origine** : maquette 1 du panneau mural, devenue son écran de veille.

```html
<div class="tb tb-photo">
  <button class="tb-photo__images" type="button" aria-label="Photo suivante">
    <svg class="est-la" viewBox="0 0 640 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true" style="--haut: #2c5583; --bas: #f6c9a0; --loin: #9fb0c6; --pres: #3f5f84; --sol: #0d2136"><use href="#tb-paysage"/></svg>
    <svg viewBox="0 0 640 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true" style="--haut: #14333a; --bas: #8fc3a5; --loin: #5f9384; --pres: #2c5f56; --sol: #0c241f"><use href="#tb-paysage"/></svg>
  </button>
  <svg width="0" height="0" aria-hidden="true"><symbol id="tb-paysage" viewBox="0 0 640 400" preserveAspectRatio="xMidYMid slice"><circle cx="371" cy="150" r="24" fill="#fff0cf"/><path d="M0 200L88 140l77-19 81 65 88 8 106-34 80-29 120 19v90H0z" fill="var(--loin)"/><path d="M0 230L95 110l100 86 105 34h50l105-80 48-72 52 58 85 72v100H0z" fill="var(--pres)"/><path d="M0 280c70 4 115 26 190 40 90 18 190 24 270 14 70-10 125-34 180-40v106H0z" fill="var(--sol)"/></symbol></svg>
  <section class="tu tb-photo__heure"><p class="tu-grand">10:42</p><p class="tu-texte tu-coupe">Sam. 26 décembre</p></section>
  <section class="tu"><div class="tu-ligne"><b class="tu-moyen">6°</b><span>Paris,<br>éclaircies</span></div><p class="tb-photo__suite tu-coupe">12:30 <b>Déjeuner</b></p></section>
</div>
```

```css
.tb-photo { --page: #0a1828; --tuile: none; --encre: #fff; --doux: #fff; --marge: 8px; position: relative; grid-template-rows: minmax(0, 1.15fr) minmax(0, 1fr); overflow: hidden; }
.tb-photo__images, .tb-photo__images::after { position: absolute; inset: 0; }
.tb-photo__images::after { content: ""; background: linear-gradient(transparent 25%, rgb(6 16 28 / .55) 55%, rgb(6 16 28 / .88)); }
.tb-photo__images > * { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; background: linear-gradient(var(--haut), var(--bas) 55%); opacity: 0; transition: opacity 1.2s; }
.tb-photo__images > .est-la { opacity: 1; }
.tb-photo .tu { grid-row: 2; align-content: end; pointer-events: none; }
.tb-photo .tu-grand, .tb-photo .tu-moyen { font-weight: 300; }
.tb-photo__heure .tu-texte { margin-top: 6px; font-weight: 500; }
.tb-photo__suite { margin-top: 4px; padding-top: 8px; border-top: 1px solid #ffffff80; font-size: clamp(14px, 14cqh, 24px); }
@media (prefers-reduced-motion: reduce) { .tb-photo__images > * { transition: none; } }
```

```js
function initCadrePhoto(root = document) {
  root.querySelectorAll('.tb-photo__images').forEach(cadre => cadre.addEventListener('click', () => {
    const images = [...cadre.children], i = images.findIndex(x => x.classList.contains('est-la'));
    images[i].classList.remove('est-la'); images[(i + 1) % images.length].classList.add('est-la');
  }));
}
```

**Pièges** : le voile est obligatoire, sinon le texte disparaît sur une photo claire. L'essayer avec une photo de neige. Remplacer les dessins par des balises `img` ; pour une photo en hauteur, l'afficher entière devant une copie floue d'elle-même. Sur un écran allumé en continu, déplacer le texte de quelques pixels de temps en temps pour ne pas marquer la dalle. Ce style change la disposition : le dire avant de l'appliquer.
