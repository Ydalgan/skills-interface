# 18. Colonne éditoriale

**Essayer** : passe d'une vue à l'autre avec les boutons 1, 2 et 3.

**Tags** : haut de page, mise en page, image

**Quand** : lancement d'un objet technique ou de design, portfolio, page d'une seule pièce.

**À dire à Claude** : « editorial grid hero », l'objet en haute colonne au milieu et les informations dans les marges.

**Reconnaître** : fond presque blanc, beaucoup de vide. L'objet traverse la page de haut en bas ; le titre en lettres géométriques passe par-dessus. Autour, de tout petits blocs calés sur la grille : une vignette, une légende, une carte, un bouton.

**Origine** : une vidéo sur les hauts de page qui sortent de l'ordinaire. Objet, textes et code originaux.

```html
<div class="tb tb-edito" data-vue="1">
  <header><b>FORME/03</b><span>Objets</span><button type="button">Commander</button></header>
  <svg class="tb-edito__objet" viewBox="0 0 120 300" role="img" aria-label="Enceinte Forme 03"><defs><linearGradient id="ed-g" x1="0" x2="1"><stop stop-color="#fdfdfd"/><stop offset=".45" stop-color="#d4d7da"/><stop offset=".8" stop-color="#8d9399"/><stop offset="1" stop-color="#c9cdd1"/></linearGradient><linearGradient id="ed-n" x1="0" x2="1"><stop stop-color="#54585d"/><stop offset=".5" stop-color="#17191c"/><stop offset="1" stop-color="#3a3e43"/></linearGradient></defs><rect x="24" y="8" width="72" height="284" rx="36" fill="url(#ed-g)"/><rect x="34" y="96" width="52" height="150" rx="26" fill="url(#ed-n)"/><g fill="none" stroke="#6d7278" stroke-width="1.5"><circle cx="60" cy="124" r="17"/><circle cx="60" cy="124" r="7"/><circle cx="60" cy="172" r="21"/><circle cx="60" cy="172" r="10"/><circle cx="60" cy="219" r="17"/></g><circle cx="60" cy="52" r="11" fill="#eceef0" stroke="#a9afb5"/><circle class="led" cx="60" cy="52" r="3" fill="#ff5a1f"/></svg>
  <h2>L'ÉCOUTE<br><span>SANS</span><br>DÉTOUR</h2>
  <nav aria-label="Vues"><button type="button" aria-pressed="true">1</button><button type="button" aria-pressed="false">2</button><button type="button" aria-pressed="false">3</button></nav>
  <p class="tb-edito__note">Trois voix, un seul bloc d'aluminium. 42 cm, 3,1 kg.</p>
  <p class="tb-edito__prix"><b>480 €</b>Livrée en mars</p>
</div>
```

```css
.tb-edito { position: relative; display: block; padding: 0 16px; background: linear-gradient(90deg, #0000 calc(50% - .5px), #0000000d 0 calc(50% + .5px), #0000 0), #f1f2f3; color: #15171a; overflow: hidden; }
.tb-edito header { position: relative; z-index: 1; display: flex; align-items: center; gap: 16px; min-height: 46px; } .tb-edito header b { margin-right: auto; letter-spacing: .06em; } .tb-edito header button { min-height: 44px; padding: 0 16px; background: #15171a; color: #fff; font-weight: 600; clip-path: polygon(0 6px, 100% 6px, 100% calc(100% - 6px), 0 calc(100% - 6px)); }
.tb-edito__objet { position: absolute; top: 0; left: 50%; height: 128%; translate: -54% -4%; rotate: 9deg; transition: translate .7s cubic-bezier(.22, 1, .36, 1), scale .7s cubic-bezier(.22, 1, .36, 1), rotate .7s cubic-bezier(.22, 1, .36, 1); } .tb-edito[data-vue="2"] .tb-edito__objet { scale: 2; translate: -50% 42%; rotate: 0deg; } .tb-edito[data-vue="3"] .tb-edito__objet { scale: 1.9; translate: -54% -26%; rotate: -14deg; }
.tb-edito h2 { position: absolute; top: 50px; left: 16px; font-size: clamp(27px, 8.5cqw, 62px); font-weight: 300; line-height: .95; letter-spacing: .01em; } .tb-edito h2 span { margin-left: 1.3em; font-weight: 800; }
.tb-edito nav { position: absolute; left: 2px; bottom: 4px; display: grid; } @container (min-width: 560px) { .tb-edito nav { display: flex; } } .tb-edito nav button { width: 44px; height: 44px; text-align: center; font-weight: 600; } .tb-edito nav [aria-pressed=true] { text-decoration: underline 2px; text-underline-offset: 5px; }
.tb-edito__note, .tb-edito__prix { position: absolute; right: 16px; width: min(26%, 170px); font-size: 13px; } .tb-edito__note { bottom: 78px; padding-top: 6px; border-top: 1px solid #15171a; } .tb-edito__prix { bottom: 14px; } .tb-edito__prix b { display: block; font-size: 20px; }
@media (prefers-reduced-motion: reduce) { .tb-edito__objet { transition: none; } }
```

```js
function initEdito(root = document) {
  root.querySelectorAll('.tb-edito').forEach(p => {
    const vues = [...p.querySelectorAll('nav button')];
    vues.forEach((b, i) => b.addEventListener('click', () => { p.dataset.vue = i + 1; vues.forEach(v => v.setAttribute('aria-pressed', v === b)); }));
  });
}
```

```css demo
.stage:has(.tb-edito) { container-type: inline-size; }
```

**Pièges** : le titre passe sur l'objet : vérifier qu'il reste lisible à toutes les largeurs. Demande une très belle image détourée. Ce style change la disposition : le dire avant de l'appliquer.
