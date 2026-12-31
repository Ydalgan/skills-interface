# 04. Plus c'est fréquent, moins ça bouge

**Essayer** : clique vite plusieurs fois sur les flèches et compare les deux listes.

**Tags** : accessibilité

**Quand** : décider si un geste mérite une animation.

**Règle** : ce qui se répète des dizaines de fois par jour répond d'un coup : sélection au clavier, raccourcis, frappe, tri, changement de ligne. Plusieurs fois par jour : moins de 200 ms. Une fois de temps en temps : une vraie animation est la bienvenue. Les durées sont des repères ajoutés ; la vidéo donne seulement le principe.

```html
<div class="fx-freq">
  <div class="demo-duo"><div class="fx-freq__liste is-anime"><b>Animé</b><ul><li>Nouveau</li><li>Récents</li><li>Chercher</li><li>Réglages</li></ul></div><div class="fx-freq__liste"><b>Immédiat</b><ul><li>Nouveau</li><li>Récents</li><li>Chercher</li><li>Réglages</li></ul></div></div>
  <div><button class="fx-focus" type="button" data-pas="-1" aria-label="Monter">↑</button> <button class="fx-focus" type="button" data-pas="1" aria-label="Descendre">↓</button></div>
</div>
```

```css
.fx-freq__liste ul { --n: 0; position: relative; margin: 0; padding: 0; list-style: none; }
.fx-freq__liste ul::before { content: ""; position: absolute; inset: 0 0 auto; height: 34px; border-radius: 8px; background: #dfe3ea; translate: 0 calc(var(--n) * 34px); }
.fx-freq__liste.is-anime ul::before { transition: translate .45s ease; } /* à éviter ici */
```

```css demo
.fx-freq { display: grid; justify-items: center; gap: 12px; width: min(380px, 100%); }
.fx-freq .demo-duo > div { min-height: 0; }
.fx-freq li { position: relative; height: 34px; padding: 0 10px; line-height: 34px; }
.fx-freq button { width: 52px; height: 44px; border: 0; border-radius: 10px; background: #fff; color: #16181d; font: inherit; font-size: 18px; cursor: pointer; }
```

```js
function initFreq(root = document) {
  root.querySelectorAll('.fx-freq').forEach(el => {
    let n = 0;
    el.addEventListener('click', e => {
      const pas = +e.target.dataset.pas;
      if (!pas) return;
      n = (n + pas + 4) % 4;
      el.querySelectorAll('ul').forEach(u => u.style.setProperty('--n', n));
    });
  });
}
```

**Pièges** : juger sur la fréquence réelle de l'utilisateur, pas sur celle d'une démonstration. Une animation plaisante au premier essai devient une attente au centième. ANIM-04 convient à des onglets, pas à une liste parcourue au clavier.
