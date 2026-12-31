# 12. Carte qui s'agrandit

**Essayer** : clique sur la carte, puis clique à nouveau.

**Tags** : carte, navigation

**Quand** : ouvrir le détail d'une carte sans perdre de vue d'où il vient : fiche client, projet, photo. Pour un contenu long ou partageable, préférer une vraie page.

**Mouvement mesuré** : c'est le même objet qui grandit, en 0,35 s environ. Le titre reste à sa place dans la carte et le contenu ajouté n'apparaît qu'à la fin. Au retour, le contenu disparaît d'abord et la carte rétrécit plus vite.

```html
<div class="fx-expand">
  <article class="fx-expand__carte">
    <button class="fx-expand__titre fx-focus" type="button" aria-expanded="false">Dossier Martin</button>
    <p>Visite prévue mardi</p>
    <div class="fx-expand__suite" inert><i></i><p>Clés à récupérer à l'agence. Prévoir les diagnostics et le plan du sous-sol.</p></div>
  </article>
</div>
```

```css
.fx-expand { position: relative; width: min(320px, 100%); height: 240px; }
.fx-expand__carte { position: absolute; left: 50%; top: 50%; translate: -50% -50%; width: 190px; height: 92px; padding: 18px; overflow: hidden; border-radius: 14px; background: #fff; color: #16181d; box-shadow: 0 8px 24px #0003; }
.fx-expand__carte.is-open { width: 100%; height: 100%; }
.fx-expand__carte p { margin: 4px 0 0; font-size: 14px; color: #555b66; white-space: nowrap; }
.fx-expand__titre { padding: 0; border: 0; background: none; color: inherit; font: inherit; font-weight: 700; cursor: pointer; }
.fx-expand__titre::after { content: ""; position: absolute; inset: 0; }
.fx-expand__suite { position: absolute; top: 76px; left: 18px; right: 18px; opacity: 0; transition: opacity .08s; }
.fx-expand__suite p { white-space: normal; margin-top: 10px; }
.fx-expand__suite i { display: block; height: 84px; border-radius: 8px; background: linear-gradient(120deg, #ffb68a, #ee7d2b); }
.is-open .fx-expand__suite { opacity: 1; transition: opacity .2s .22s; }
```

```js
function initExpand(root = document) {
  root.querySelectorAll('.fx-expand__carte').forEach(carte => {
    const btn = carte.querySelector('.fx-expand__titre'), suite = carte.querySelector('.fx-expand__suite');
    let anim;
    const basculer = ouvrir => {
      const taille = () => { const s = getComputedStyle(carte); return { width: s.width, height: s.height }; };
      const de = taille(); // taille affichée, même en plein mouvement
      anim?.cancel();
      carte.classList.toggle('is-open', ouvrir);
      btn.setAttribute('aria-expanded', ouvrir);
      suite.inert = !ouvrir;
      const ressort = getComputedStyle(carte).getPropertyValue('--fx-spring-soft').trim();
      anim = carte.animate([de, taille()], { duration: fxMs(ouvrir ? 420 : 260), easing: ouvrir && CSS.supports('transition-timing-function', ressort) ? ressort : 'cubic-bezier(.22, 1, .36, 1)' });
    };
    btn.addEventListener('click', () => basculer(!carte.classList.contains('is-open')));
    carte.addEventListener('keydown', e => { if (e.key === 'Escape' && carte.classList.contains('is-open')) { basculer(false); btn.focus(); } });
  });
}
```

**Pièges** : la carte est en position absolue dans un conteneur de taille fixe, sinon elle pousse ses voisines à chaque image. Dans une grille, laisser la case en place et n'agrandir que la carte, avec un `z-index`. En React avec Motion, l'équivalent est `layoutId`.
