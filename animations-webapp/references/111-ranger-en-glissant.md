# 111. Ligne qu'on déplace

**Essayer** : tire une ligne par sa poignée, ou utilise les flèches du clavier dessus.

**Tags** : liste, tactile

**Quand** : priorités, étapes, ordre d'affichage : listes de vingt lignes au plus.

**À dire à Claude** : « drag to reorder », la ligne tenue penche et les autres lui font de la place.

**Mouvement mesuré** : la ligne se soulève et penche de 2°, les voisines glissent d'un cran en 0,2 s, puis elle se pose.

```html
<ul class="mi-ordre"><li><span>Courir une demi-heure</span><button type="button" aria-label="Déplacer Courir une demi-heure"></button></li><li><span>Appeler la banque</span><button type="button" aria-label="Déplacer Appeler la banque"></button></li><li><span>Acheter des fleurs</span><button type="button" aria-label="Déplacer Acheter des fleurs"></button></li><li><span>Lire un chapitre</span><button type="button" aria-label="Déplacer Lire un chapitre"></button></li></ul>
```

```css
.mi-ordre { display: grid; gap: 8px; width: min(280px, 100%); margin: 0; padding: 0; list-style: none; color: #3b0f28; } .mi-ordre li { display: flex; align-items: center; height: 50px; padding: 0 3px 0 16px; border-radius: 14px; background: #fff; font-weight: 600; } .mi-ordre span { flex: 1; }
.mi-ordre button { width: 44px; height: 44px; border: 0; border-radius: 11px; background: linear-gradient(#b3568a 0 0) 50% 18px / 18px 2.5px no-repeat, linear-gradient(#b3568a 0 0) 50% 25px / 18px 2.5px no-repeat; cursor: grab; touch-action: none; } .mi-ordre button:focus-visible { outline: 3px solid #b3266f; }
.mi-ordre.is-tri li { transition: translate .2s var(--fx-out); } .mi-ordre li.is-tenu { position: relative; z-index: 1; rotate: -2deg; box-shadow: 0 10px 22px #7a1a4a40; transition: none !important; } .mi-ordre li.is-tenu button { cursor: grabbing; }
@media (prefers-reduced-motion: reduce) { .mi-ordre.is-tri li { transition: none; } .mi-ordre li.is-tenu { rotate: 0deg; } }
```

```js
function initOrdre(root = document) {
  root.querySelectorAll('.mi-ordre').forEach(liste => {
    const dire = fxLive(liste);
    const placer = (li, de, a) => { // pose la ligne à sa nouvelle place, puis annonce
      if (a === de) return;
      const autres = [...liste.children].filter(x => x !== li);
      liste.insertBefore(li, autres[a] ?? null);
      dire.textContent = `${li.firstElementChild.textContent}, position ${a + 1} sur ${liste.children.length}`;
      liste.dispatchEvent(new CustomEvent('fx:change', { bubbles: true, detail: { de, a } }));
    };
    liste.addEventListener('pointerdown', e => {
      const poignee = e.target.closest('button');
      if (!poignee || e.button) return;
      const li = poignee.closest('li'), lignes = [...liste.children], de = lignes.indexOf(li), cran = lignes[1].offsetTop - lignes[0].offsetTop, y0 = e.clientY;
      let a = de;
      poignee.setPointerCapture(e.pointerId); liste.classList.add('is-tri'); li.classList.add('is-tenu');
      const suivre = m => {
        const d = fxClamp(m.clientY - y0, -de * cran - 12, (lignes.length - 1 - de) * cran + 12);
        li.style.translate = `0 ${d}px`; a = fxClamp(de + Math.round(d / cran), 0, lignes.length - 1);
        lignes.forEach((x, i) => { if (x !== li) x.style.translate = `0 ${i > de && i <= a ? -cran : i < de && i >= a ? cran : 0}px`; });
      };
      const fin = f => {
        poignee.removeEventListener('pointermove', suivre); poignee.removeEventListener('pointerup', fin); poignee.removeEventListener('pointercancel', fin);
        if (f.type === 'pointercancel') a = de;
        const reste = parseFloat(li.style.translate.split(' ')[1] ?? 0) - (a - de) * cran;
        liste.classList.remove('is-tri'); li.classList.remove('is-tenu'); lignes.forEach(x => { x.style.translate = ''; });
        placer(li, de, a);
        li.animate({ translate: [`0 ${reste}px`, '0 0'], rotate: ['-2deg', '0deg'] }, { duration: fxMs(220), easing: 'cubic-bezier(.22, 1, .36, 1)' });
      };
      poignee.addEventListener('pointermove', suivre); poignee.addEventListener('pointerup', fin); poignee.addEventListener('pointercancel', fin);
    });
    liste.addEventListener('keydown', e => {
      const d = { ArrowUp: -1, ArrowDown: 1 }[e.key], li = e.target.closest('li');
      if (!d || !li) return;
      e.preventDefault();
      const lignes = [...liste.children], de = lignes.indexOf(li), a = fxClamp(de + d, 0, lignes.length - 1);
      placer(li, de, a); e.target.focus();
    });
  });
}
```

```css demo
.stage { background: #ffc7dd; }
```

**Pièges** : `touch-action: none` seulement sur la poignée, sinon la page ne défile plus au doigt. Pour une longue liste, ajouter « Mettre en premier ».
