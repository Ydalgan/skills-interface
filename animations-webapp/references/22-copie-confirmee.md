# 22. Copié, puis retour

**Essayer** : clique sur « Copier ».

**Tags** : bouton, confirmation

**Quand** : copier un code, un lien, un IBAN, une adresse. La réponse s'affiche là où l'on a cliqué, sans message ailleurs.

**Mouvement mesuré** : le bouton devient vert avec une coche, le texte copié se surligne, puis tout revient seul à l'état de départ après 1 s environ.

```html
<div class="fx-copy">
  <code>VISITE-7Q4K</code>
  <button class="fx-focus" type="button"><span>Copier</span><span aria-hidden="true">✓ Copié</span></button>
</div>
```

```css
.fx-copy { display: grid; gap: 14px; justify-items: center; padding: 22px; border-radius: 18px; background: #f3ede2; color: #1d1a16; }
.fx-copy code { padding: 8px 12px; border-radius: 8px; font: 600 20px/1.3 ui-monospace, monospace; letter-spacing: .06em; transition: background .25s; }
.fx-copy button { display: grid; place-items: center; min-width: 130px; padding: 13px 22px; border: 0; border-radius: 26px; background: #241c10; color: #fff; font: inherit; font-weight: 600; cursor: pointer; transition: background .15s; }
.fx-copy button span { grid-area: 1 / 1; transition: opacity .15s, translate .2s var(--fx-out); }
.fx-copy button span + span, .fx-copy.is-copied button span:first-child { opacity: 0; translate: 0 6px; }
.fx-copy.is-copied button span + span { opacity: 1; translate: 0; }
.fx-copy.is-copied button { background: #12833f; }
.fx-copy.is-copied code { background: #bfe6cb; }
@media (prefers-reduced-motion: reduce) { .fx-copy * { transition: none !important; } }
```

```js
function initCopy(root = document) {
  const copier = async (texte, hote) => {
    try { await navigator.clipboard.writeText(texte); } catch {
      // Page en http ou permission refusée : ancienne méthode.
      const t = Object.assign(document.createElement('textarea'), { value: texte, className: 'fx-sr' });
      hote.append(t); t.select();
      const ok = document.execCommand('copy');
      t.remove();
      if (!ok) throw new Error();
    }
  };
  root.querySelectorAll('.fx-copy').forEach(el => {
    const btn = el.querySelector('button'), live = fxLive(btn);
    let minuterie;
    btn.addEventListener('click', async () => {
      live.textContent = '';
      try { await copier(el.querySelector('code').textContent, el); btn.focus({ preventScroll: true }); } catch { live.className = ''; live.textContent = 'Copie refusée, sélectionne le texte.'; return; }
      live.className = 'fx-sr'; live.textContent = 'Copié';
      el.classList.add('is-copied');
      clearTimeout(minuterie);
      minuterie = setTimeout(() => el.classList.remove('is-copied'), 1400);
    });
  });
}
```

**Pièges** : n'afficher « Copié » que si la copie a réussi. Les deux libellés sont superposés, donc le bouton ne change pas de largeur.
