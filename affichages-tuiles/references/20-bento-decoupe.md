# 20. Bento découpé

**Essayer** : touche une image pour l'agrandir.

**Tags** : haut de page, mise en page, image

**Quand** : produit à montrer en usage, lieu, restaurant, atelier : deux ou trois bonnes photos.

**À dire à Claude** : « diagonal bento hero », des blocs aux coins coupés qui s'emboîtent.

**Reconnaître** : une grille de blocs arrondis dont certains coins sont coupés en biais. Les coupes se font face et laissent un joint régulier entre les blocs. Le titre a son propre bloc, sans image ; l'objet seul occupe le coin en bas à droite.

**Origine** : une vidéo sur les hauts de page qui sortent de l'ordinaire. Scènes, marque et code originaux ; l'agrandissement au toucher est un ajout.

```html
<div class="tb tb-decoupe">
  <section><h2>Filtre<b>2</b></h2><p>Un vrai café, où que tu sois.</p><button type="button">Voir l'objet ›</button></section>
  <button class="b" type="button" aria-label="Agrandir : le lever du jour au bivouac" aria-pressed="false"><svg viewBox="0 0 300 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 0h300v200H0z" fill="#e8a45c"/><circle cx="205" cy="82" r="34" fill="#fff0d2"/><path d="M0 120l70-52 48 40 60-58 122 92v58H0z" fill="#7a4630"/><path d="M0 158l90-32 80 26 130-38v86H0z" fill="#3b2219"/><path d="M96 170l34-52 34 52z" fill="#f3d9ae"/><path d="M130 118l34 52h-24z" fill="#c98f52"/></svg></button>
  <button class="c" type="button" aria-label="Agrandir : le café qui coule" aria-pressed="false"><svg viewBox="0 0 300 200" aria-hidden="true"><path d="M96 20h88l-22 56h-44z" fill="#e9e2d6"/><path d="M104 34h72l-6 14h-60z" fill="#3a2017"/><path d="M140 76v44" stroke="#b9743a" stroke-width="5"/><path d="M100 104h80v44a22 22 0 0 1-22 22h-36a22 22 0 0 1-22-22z" fill="#f4eee4"/><path d="M180 116h14a13 13 0 0 1 0 28h-14" fill="none" stroke="#f4eee4" stroke-width="8"/><path d="M106 124h68v22a18 18 0 0 1-18 18h-32a18 18 0 0 1-18-18z" fill="#7b4426"/></svg></button>
  <div class="d"><svg viewBox="0 0 100 100" role="img" aria-label="Cafetière Filtre 2"><g transform="rotate(24 50 50)"><rect x="33" y="6" width="34" height="88" rx="15" fill="#3d4247"/><rect x="33" y="40" width="34" height="13" fill="#e8a45c"/><rect x="39" y="12" width="5" height="74" rx="2.5" fill="#ffffff40"/></g></svg></div>
</div>
```

```css
.tb-decoupe { --e: 8px; --k: 34px; position: relative; display: block; padding: 0; background: #f3efe8; color: #2b1912; }
.tb-decoupe > * { position: absolute; transition: inset .45s cubic-bezier(.5, 0, .2, 1), clip-path .45s cubic-bezier(.5, 0, .2, 1); } .tb-decoupe svg { display: block; width: 100%; height: 100%; }
.tb-decoupe section { inset: var(--e) 52% 54% var(--e); display: grid; align-content: center; justify-items: start; gap: 2px; padding: 4px 8px 4px 12px; } .tb-decoupe h2 { font-size: clamp(30px, 9.5cqw, 54px); font-weight: 300; line-height: .95; letter-spacing: -.05em; } .tb-decoupe h2 b { margin-left: .15em; color: #a8551a; } .tb-decoupe section button { min-height: 44px; font-weight: 700; }
.tb-decoupe .b, .tb-decoupe .c, .tb-decoupe .d { overflow: hidden; border-radius: 20px; }
.tb-decoupe .b { inset: var(--e) var(--e) 44% 48%; clip-path: polygon(0 0, 100% 0, 100% 100%, var(--k) 100%, 0 calc(100% - var(--k))); }
.tb-decoupe .c { background: linear-gradient(#59382a 75%, #2c1912 0); inset: 46% 31% var(--e) var(--e); clip-path: polygon(0 0, calc(69.5% - var(--k) * .42) 0, calc(69.5% + var(--k) * .75) calc(10% + var(--k) * .75), 100% calc(10% + var(--k) * .75), 100% calc(100% - 60px), calc(100% - 60px) 100%, 0 100%); }
.tb-decoupe .d { inset: calc(56% + var(--e)) var(--e) var(--e) calc(69% + var(--e)); padding: 6px; background: #ddd4c5; }
.tb-decoupe [aria-pressed=true] { z-index: 1; inset: var(--e); clip-path: polygon(0 0, 100% 0, 100% 0, 100% 100%, 100% 100%, 0 100%, 0 0); } .tb-decoupe .b[aria-pressed=true] { clip-path: polygon(0 0, 100% 0, 100% 100%, 0 100%, 0 100%); }
@media (prefers-reduced-motion: reduce) { .tb-decoupe > * { transition: none; } }
```

```js
function initDecoupe(root = document) {
  root.querySelectorAll('.tb-decoupe').forEach(p => p.querySelectorAll('[aria-pressed]').forEach(b => b.addEventListener('click', () => { const on = b.getAttribute('aria-pressed') !== 'true'; p.querySelectorAll('[aria-pressed]').forEach(x => x.setAttribute('aria-pressed', x === b && on)); })));
}
```

```css demo
.stage:has(.tb-decoupe) { container-type: inline-size; }
```

**Pièges** : garder partout la même largeur de joint et le même angle, sinon l'emboîtement a l'air d'une erreur. Le sujet de la photo ne doit pas tomber dans un coin coupé.
