# 15. Glassmorphism en volume

**Essayer** : déplace la vitre devant les boules, puis passe à la version cannelée.

**Tags** : verre, 3D, haut de page

**Quand** : page d'accueil, annonce, affiche, écran de connexion ou de fin : une seule phrase devant un beau décor.

**Reconnaître** : une seule vitre, claire, presque sans flou ni couleur. Elle dévie ce qu'elle recouvre : une boule à cheval sur le bord paraît cassée en deux. Derrière, quelques volumes mats en 3D flottent avec leur ombre au sol, dans deux ou trois couleurs sourdes. Un fin reflet dessine le bord. Texte blanc centré, petites mentions en capitales aux quatre coins.

**À dire à Claude** : « glassmorphism avec réfraction, une vitre claire devant des volumes 3D mats ». Sans le mot « réfraction », on obtient des tuiles floues comme AFFICHAGE-06.

**Deux versions** : lisse, devant des boules crème et ardoise sur fond taupe ; cannelée, plus grande, devant des volumes vert citron sur fond gris-bleu, avec une marge où le décor reste intact.

**Origine** : les deux images montrées pour « glassmorphism » dans une vidéo sur le nom des styles. Décor et code originaux ; le fond taupe est plus foncé que dans la vidéo, pour que le texte blanc se lise.

```html
<div class="tb tb-volume" data-verre="lisse">
  <canvas aria-hidden="true"></canvas>
  <p>Atelier Lune</p><p>Hiver 2026</p>
  <section class="tb-volume__vitre" tabindex="0" role="group" aria-label="Vitre, à déplacer avec les flèches"><h2>Prends<br>de la hauteur</h2><span>Un pas de côté suffit</span></section>
  <div role="group" aria-label="Verre"><button type="button" data-choix="lisse" aria-pressed="true">Lisse</button><button type="button" data-choix="cannele" aria-pressed="false">Cannelé</button></div><p>Effet verre</p>
</div>
```

```css
.tb-volume { --encre: #fff; position: relative; display: block; padding: 0; overflow: hidden; background: #7a6d62; }
.tb-volume[data-verre=cannele] { --encre: #14200a; background: #a9bccb; }
.tb-volume canvas { position: absolute; inset: 0; width: 100%; height: 100%; }
.tb-volume > :is(p, div) { position: absolute; z-index: 1; font-size: 12px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; }
.tb-volume > p { top: 14px; left: 16px; } .tb-volume > p + p { left: auto; right: 16px; } .tb-volume > div ~ p { top: auto; right: 16px; bottom: 14px; left: auto; }
.tb-volume > div { left: 6px; bottom: 0; display: flex; }
.tb-volume > div button { min-width: 44px; min-height: 44px; padding: 0 10px; font: inherit; letter-spacing: inherit; text-transform: inherit; }
.tb-volume > div button[aria-pressed=true] { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 5px; }
.tb-volume__vitre { position: absolute; top: 0; left: 0; display: grid; place-content: center; gap: 8px; padding: 12px; text-align: center; cursor: grab; touch-action: pan-y; user-select: none; -webkit-user-select: none; }
.tb-volume__vitre:active { cursor: grabbing; } .tb-volume__vitre:focus-visible { outline: 2px solid var(--encre); outline-offset: 4px; border-radius: 14px; }
.tb-volume h2 { font-size: 20px; font-weight: 800; line-height: 1.15; text-transform: uppercase; } .tb-volume__vitre span { font-size: 15px; font-weight: 500; }
```

```js
// Une boule mate : lumière en haut, ombre en bas.
function boule(c, x, y, r, [clair, moyen, sombre], lx = .3) {
  const g = c.createRadialGradient(x + lx * r, y - .5 * r, r * .05, x + lx * r * .4, y - .2 * r, r * 1.25);
  g.addColorStop(0, clair); g.addColorStop(.42, moyen); g.addColorStop(1, sombre);
  c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
}
function ombre(c, x, y, l, h) {
  c.save(); c.translate(x, y); c.scale(l, h);
  const g = c.createRadialGradient(0, 0, 0, 0, 0, 1);
  g.addColorStop(0, 'rgb(45 32 22 / .75)'); g.addColorStop(.45, 'rgb(45 32 22 / .4)'); g.addColorStop(1, 'rgb(45 32 22 / 0)');
  c.fillStyle = g; c.fillRect(-1, -1, 2, 2); c.restore();
}
// Le décor. Pour une photo : remplacer le contenu par c.drawImage(photo, …).
function decorVerre(c, L, H, verre) {
  const m = L / 2, fond = c.createLinearGradient(0, 0, 0, H), u = H / 100;
  if (verre === 'lisse') {
    fond.addColorStop(0, '#75685e'); fond.addColorStop(.7, '#7d7065'); fond.addColorStop(1, '#80736a'); c.fillStyle = fond; c.fillRect(0, 0, L, H);
    ombre(c, m - 38 * u, 86 * u, 24 * u, 6 * u); ombre(c, m + 2 * u, 95 * u, 18 * u, 5 * u);
    const creme = ['#fbf1d6', '#dccfb0', '#6d5c48'], ardoise = ['#93a9b8', '#5c7080', '#1f2a33'];
    boule(c, m - 21 * u, 22 * u, 11 * u, creme); boule(c, m + 22 * u, 31 * u, 20 * u, ardoise); boule(c, m - 18 * u, 53 * u, 20 * u, ardoise);
    boule(c, m + 34 * u, 62 * u, 12 * u, creme); boule(c, m + 9 * u, 78 * u, 14 * u, creme);
  } else {
    fond.addColorStop(0, '#a6bac9'); fond.addColorStop(1, '#b4c2d2'); c.fillStyle = fond; c.fillRect(0, 0, L, H);
    const citron = ['#fbf6d8', '#cfe352', '#6da60f'], n = Math.ceil(L / (112 * u));
    for (let i = -n; i <= n; i++) { const d = m + i * 112 * u; [[-40, 10, 23], [15, 20, 9], [-10, 48, 20], [33, 55, 17], [-22, 77, 14], [12, 83, 13], [48, 88, 18], [-52, 42, 11]].forEach(([x, y, r]) => boule(c, d + x * u, y * u, r * u, citron, -.45)); }
  }
}
// Recalcule chaque point de la vitre : il montre un autre endroit du décor.
function refracter(source, L, H, v, verre, e) {
  const { data: s } = source, l = Math.round(v.l * e), h = Math.round(v.h * e), x0 = Math.round(v.x * e), y0 = Math.round(v.y * e);
  const image = new ImageData(l, h), d = image.data, rayon = 12 * e, bord = 11 * e, strie = Math.max(9, v.h / 18) * e, cx = l / 2, cy = h / 2;
  for (let y = 0; y < h; y++) for (let x = 0; x < l; x++) {
    const px = x + .5 - cx, py = y + .5 - cy, qx = Math.abs(px) - cx + rayon, qy = Math.abs(py) - cy + rayon;
    const dedans = rayon - (qx > 0 && qy > 0 ? Math.sqrt(qx * qx + qy * qy) : Math.max(qx, qy, 0)) - Math.min(Math.max(qx, qy), 0); // distance au bord
    if (dedans <= 0) continue;
    let sx, sy = cy + py, eclat = 0;
    if (verre === 'lisse') { // loupe légère, et bord biseauté qui tire l'image vers l'intérieur
      const biseau = Math.max(0, 1 - dedans / bord) ** 2 * 16 * e;
      sx = cx + px * .84 - Math.sign(px) * (qx > qy ? biseau : 0); sy = cy + py * .84 - Math.sign(py) * (qy >= qx ? biseau : 0);
    } else { // chaque cannelure est une petite lentille
      const t = (x / strie) % 1 - .5;
      sx = (Math.floor(x / strie) + .5 + t * 2.7) * strie; eclat = Math.abs(t * 2) ** 10 * 16 - Math.max(0, t) ** 3 * 70;
    }
    const fx = Math.min(L - 2, Math.max(0, sx + x0)), fy = Math.min(H - 2, Math.max(0, sy + y0)), ix = fx | 0, iy = fy | 0, ax = fx - ix, ay = fy - iy, k = (iy * L + ix) * 4, o = (y * l + x) * 4;
    const w1 = (1 - ax) * (1 - ay), w2 = ax * (1 - ay), w3 = (1 - ax) * ay, w4 = ax * ay, b = k + L * 4; // moyenne des quatre points voisins
    const rouge = s[k] * w1 + s[k + 4] * w2 + s[b] * w3 + s[b + 4] * w4, vert = s[k + 1] * w1 + s[k + 5] * w2 + s[b + 1] * w3 + s[b + 5] * w4, bleu = s[k + 2] * w1 + s[k + 6] * w2 + s[b + 2] * w3 + s[b + 6] * w4;
    let force = 1;
    if (verre === 'lisse') { // derrière le texte blanc, une zone trop claire s'assombrit en douceur
      const clarte = .3 * rouge + .59 * vert + .11 * bleu, zone = Math.min(1, Math.max(0, 1.9 - 1.9 * Math.hypot(px / (l * .56), py / (h * .42))));
      eclat = 5; force = 1 - zone * Math.max(0, 1 - 112 / clarte);
    }
    d[o] = rouge * force + eclat; d[o + 1] = vert * force + eclat; d[o + 2] = bleu * force + eclat; d[o + 3] = Math.min(1, dedans) * 255;
  }
  return image;
}
function initVolume(root = document) {
  root.querySelectorAll('.tb-volume').forEach(p => {
    const toile = p.querySelector('canvas'), c = toile.getContext('2d'), vitre = p.querySelector('.tb-volume__vitre'), tampon = document.createElement('canvas');
    let source, v = { x: 0, y: 0, l: 0, h: 0 }, e = 1, place = [.5, .5], prevu = 0; // place : de 0 à 1 dans l'espace libre
    const peindre = () => {
      prevu = 0;
      if (!source) return;
      const libreX = p.clientWidth - v.l, libreY = p.clientHeight - v.h;
      v.x = libreX * place[0]; v.y = libreY * place[1];
      vitre.style.translate = `${v.x}px ${v.y}px`;
      c.setTransform(1, 0, 0, 1, 0, 0); c.putImageData(source, 0, 0);
      const image = refracter(source, toile.width, toile.height, v, p.dataset.verre, e);
      tampon.width = image.width; tampon.height = image.height; tampon.getContext('2d').putImageData(image, 0, 0);
      c.drawImage(tampon, Math.round(v.x * e), Math.round(v.y * e));
      c.setTransform(e, 0, 0, e, v.x * e, v.y * e); // le fin reflet du bord
      const g = c.createLinearGradient(0, 0, v.l, v.h);
      const vif = p.dataset.verre === 'lisse' ? 1 : .5;
      [[0, .55], [.35, .12], [.65, .15], [1, .7]].forEach(([n, a]) => g.addColorStop(n, `rgb(255 250 235 / ${a * vif})`));
      c.strokeStyle = g; c.lineWidth = 1.4; c.beginPath(); c.roundRect(.7, .7, v.l - 1.4, v.h - 1.4, 11.5); c.stroke();
    };
    const demander = () => { prevu ||= requestAnimationFrame(peindre); };
    const preparer = () => {
      const L = p.clientWidth, H = p.clientHeight;
      if (!L || !H) return;
      e = Math.min(2, devicePixelRatio || 1); toile.width = Math.round(L * e); toile.height = Math.round(H * e);
      const lisse = p.dataset.verre === 'lisse';
      v.l = lisse ? Math.min(210, L * .66) : L * .82; v.h = lisse ? Math.min(230, H * .6) : H - 92;
      vitre.style.width = v.l + 'px'; vitre.style.height = v.h + 'px';
      c.setTransform(e, 0, 0, e, 0, 0); decorVerre(c, L, H, p.dataset.verre);
      source = c.getImageData(0, 0, toile.width, toile.height);
      peindre();
    };
    const bouger = (dx, dy) => { place = [[dx, p.clientWidth - v.l], [dy, p.clientHeight - v.h]].map(([d, libre], i) => Math.min(1, Math.max(0, place[i] + d / (libre || 1)))); demander(); };
    vitre.addEventListener('pointerdown', ev => { vitre.setPointerCapture(ev.pointerId); });
    vitre.addEventListener('pointermove', ev => { if (vitre.hasPointerCapture(ev.pointerId)) bouger(ev.movementX, ev.movementY); });
    vitre.addEventListener('keydown', ev => {
      const pas = { ArrowLeft: [-12, 0], ArrowRight: [12, 0], ArrowUp: [0, -12], ArrowDown: [0, 12] }[ev.key];
      if (pas) { ev.preventDefault(); bouger(...pas); }
    });
    p.querySelectorAll('[data-choix]').forEach(b => b.addEventListener('click', () => {
      p.dataset.verre = b.dataset.choix; place = [.5, .5];
      p.querySelectorAll('[data-choix]').forEach(x => x.setAttribute('aria-pressed', x === b));
      preparer();
    }));
    new ResizeObserver(preparer).observe(p);
  });
}
```

**Pièges** : une seule vitre par écran, et peu de texte dessus. L'effet a besoin de formes franches derrière : sur un fond uni, on ne voit rien. L'image n'est recalculée que lorsque la vitre bouge ; ne pas l'animer en continu sur un petit appareil. Une photo venue d'un autre site bloque le calcul : l'héberger avec la page.
