# 08. Recherche qui s'ouvre

**Essayer** : clique sur la loupe, puis Échap.

**Tags** : formulaire, bouton

**Quand** : recherche secondaire dans un en-tête chargé. Si chercher est l'action principale de l'écran, laisser le champ ouvert en permanence.

**Mouvement mesuré** : un rond avec une loupe s'élargit en champ, dépasse d'environ 5 % puis se cale. L'icône reste à gauche, l'invite « Rechercher » et le curseur de saisie sont prêts tout de suite.

```html
<form class="fx-search" role="search">
  <button class="fx-search__btn fx-focus" type="submit" aria-label="Ouvrir la recherche" aria-expanded="false">
    <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>
  </button>
  <input class="fx-search__input" type="search" name="q" placeholder="Rechercher" aria-label="Rechercher" autocomplete="off" inert>
</form>
```

```css
.fx-search { display: flex; width: 48px; height: 48px; max-width: 100%; border-radius: 99px; background: var(--fx-ink); color: #fff; overflow: hidden; transition: width .28s var(--fx-out); }
.fx-search.is-open { width: 270px; transition: width .5s var(--fx-spring-soft); }
.fx-search:focus-within { outline: 3px solid var(--fx-focus); outline-offset: 3px; }
.fx-search__btn { flex: none; display: grid; place-items: center; width: 48px; height: 48px; padding: 0; border: 0; border-radius: 50%; background: none; color: inherit; cursor: pointer; }
.fx-search .fx-search__btn:focus-visible { outline: none; }
.fx-search__input { flex: 1; min-width: 0; padding: 0 20px 0 2px; border: 0; background: none; color: inherit; font: inherit; font-size: 16px; outline: none; opacity: 0; transition: opacity .15s; appearance: none; }
.fx-search__input::placeholder { color: var(--fx-muted); opacity: 1; }
.fx-search.is-open .fx-search__input { opacity: 1; }
@media (prefers-reduced-motion: reduce) { .fx-search, .fx-search.is-open, .fx-search__input { transition: none; } }
```

```js
function initSearch(root = document) {
  root.querySelectorAll('.fx-search').forEach(form => {
    const btn = form.querySelector('button'), input = form.querySelector('input');
    const set = open => {
      form.classList.toggle('is-open', open);
      input.inert = !open;
      btn.setAttribute('aria-expanded', open);
      btn.setAttribute('aria-label', open ? 'Lancer la recherche' : 'Ouvrir la recherche');
    };
    form.addEventListener('submit', e => {
      const open = form.classList.contains('is-open');
      if (open && input.value.trim()) return; // recherche normale
      e.preventDefault();
      if (!open) set(true);
      input.focus(); // synchrone : sinon iOS n'ouvre pas le clavier
    });
    form.addEventListener('focusout', e => { if (!form.contains(e.relatedTarget) && !input.value) set(false); });
    form.addEventListener('keydown', e => { if (e.key === 'Escape' && form.classList.contains('is-open')) { e.preventDefault(); input.value = ''; btn.focus(); set(false); } });
  });
}
```

```js demo
document.querySelector('.fx-search').addEventListener('submit', e => e.preventDefault());
```

**Pièges** : garder 16 px au moins dans le champ, sinon iOS zoome. Ne pas refermer un champ rempli. Réserver la place dans l'en-tête, ou ancrer le champ à droite, pour ne pas pousser les autres éléments.
