# 43. Barre sur la sélection

**Essayer** : sélectionne quelques mots, puis touche G.

**Tags** : menu, texte

**Quand** : éditeur de texte, commentaire, relecture, surlignage. Les commandes viennent au texte choisi, sans trajet jusqu'au haut de la page.

**À dire à Claude** : « floating toolbar ancrée à la sélection ».

**Mouvement mesuré** : la barre apparaît juste au-dessus de la sélection, centrée sur elle, et la suit quand elle s'agrandit. Elle disparaît avec la sélection.

```html
<div class="fx-redac" contenteditable="true" role="textbox" aria-multiline="true" aria-label="Compte rendu" spellcheck="false"><p>La relecture finit mercredi.</p><p>On ouvre la boutique vendredi, avec la nouvelle page des prix.</p></div>
<div class="fx-barre" role="toolbar" aria-label="Mise en forme"><button type="button" data-ordre="bold" aria-label="Gras"><b>G</b></button><button type="button" data-ordre="italic" aria-label="Italique"><i>I</i></button><button type="button" data-ordre="underline" aria-label="Souligné"><u>S</u></button></div>
```

```css
.fx-barre { position: fixed; top: 0; left: 0; z-index: 5; display: flex; padding: 4px; border-radius: 12px; background: #fff; color: #15161a; box-shadow: 0 6px 20px rgb(0 0 0 / .35); opacity: 0; scale: .9; visibility: hidden; transition: opacity .12s, scale .16s var(--fx-out), visibility 0s .12s; }
.fx-barre.est-la { opacity: 1; scale: 1; visibility: visible; transition: opacity .12s, scale .16s var(--fx-out); }
.fx-barre button { width: 44px; height: 40px; border: 0; border-radius: 8px; background: none; color: inherit; font: 500 17px Georgia, serif; cursor: pointer; }
.fx-barre button:is(:hover, :focus-visible, [aria-pressed=true]) { background: #dfe5f2; }
@media (prefers-reduced-motion: reduce) { .fx-barre, .fx-barre.est-la { scale: 1; transition: none; } }
```

```js
function initBarre(root = document) {
  root.querySelectorAll('.fx-redac').forEach(zone => {
    const barre = zone.nextElementSibling, doc = zone.ownerDocument;
    const placer = () => {
      const s = doc.getSelection();
      const ok = s.rangeCount && !s.isCollapsed && zone.contains(s.anchorNode) && zone.contains(s.focusNode);
      barre.classList.toggle('est-la', !!ok);
      if (!ok) return;
      const r = s.getRangeAt(0).getBoundingClientRect(), l = barre.offsetWidth, h = barre.offsetHeight;
      const haut = r.top - h - 8; // pas la place au-dessus : la barre passe dessous
      barre.style.left = `${fxClamp(r.left + r.width / 2 - l / 2, 8, innerWidth - l - 8)}px`;
      barre.style.top = `${haut < 8 ? Math.min(r.bottom + 8, innerHeight - h - 8) : haut}px`;
      barre.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', doc.queryCommandState(b.dataset.ordre)));
    };
    doc.addEventListener('selectionchange', placer);
    addEventListener('scroll', placer, { passive: true, capture: true }); addEventListener('resize', placer);
    barre.addEventListener('pointerdown', e => e.preventDefault()); // la sélection reste
    barre.addEventListener('click', e => { const b = e.target.closest('button'); if (b) { doc.execCommand(b.dataset.ordre); placer(); } });
    zone.addEventListener('keydown', e => { if (e.key === 'Escape') doc.getSelection().collapseToEnd(); });
  });
}
```

```css demo
.fx-redac { width: min(320px, 100%); padding: 40px 18px 18px; border-radius: 16px; background: #15161a; color: #fff; font-size: 17px; line-height: 1.55; } .fx-redac p { margin: 0 0 6px; } .fx-redac::selection, .fx-redac ::selection { background: #2f5fe0; color: #fff; }
```

**Pièges** : sur téléphone, le système affiche déjà « Copier » au-dessus de la sélection : placer la barre en bas de l'écran. Garder les raccourcis Ctrl B et Ctrl I. `execCommand` est ancien mais garde l'annulation ; dans un vrai éditeur (Tiptap, ProseMirror), appeler ses commandes à la place.
