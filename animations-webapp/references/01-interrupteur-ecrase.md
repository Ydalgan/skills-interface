# 01. Interrupteur écrasé

**Essayer** : clique plusieurs fois.

**Tags** : interrupteur, bouton

**Quand** : réglage binaire à effet immédiat. Pour un choix validé plus tard par « Enregistrer », utiliser une case à cocher.

**Mouvement** : la pastille s'étire en partant, s'écrase contre le bord d'arrivée, puis reprend sa forme.

**Source** : l'interrupteur est immobile dans la première vidéo, les valeurs étaient donc déduites du titre. La vidéo « 11 app buttons » le montre ensuite en action : la pastille s'allonge bien en traversant, dépasse un peu, puis redevient ronde, en 0,25 s environ. La piste se colore en même temps.

```html
<button class="fx-switch fx-focus" type="button" role="switch" aria-checked="false" aria-label="Notifications">
  <span class="fx-switch__thumb"></span>
</button>
```

```css
.fx-switch { width: 64px; height: 34px; padding: 4px; border: 0; border-radius: 99px; background: #85857f; cursor: pointer; transition: background .25s; }
.fx-switch__thumb { display: block; width: 26px; height: 26px; border-radius: 50%; background: #fff; transition: translate .28s cubic-bezier(.5, 0, .2, 1); }
.fx-switch[aria-checked="true"] { background: var(--fx-ink); }
.fx-switch[aria-checked="true"] .fx-switch__thumb { translate: 30px; }
@media (prefers-reduced-motion: reduce) { .fx-switch__thumb { transition: none; } }
```

```js
function initSwitch(root = document) {
  root.querySelectorAll('.fx-switch').forEach(sw => {
    const thumb = sw.firstElementChild;
    sw.addEventListener('click', () => {
      const on = sw.getAttribute('aria-checked') !== 'true';
      sw.setAttribute('aria-checked', on);
      sw.dispatchEvent(new CustomEvent('fx:change', { bubbles: true, detail: { on } }));
      if (fxReduced()) return;
      thumb.style.transformOrigin = on ? 'right center' : 'left center'; // s'écrase contre le bord atteint
      thumb.getAnimations().filter(a => a.id === 'squash').forEach(a => a.cancel());
      thumb.animate([
        { scale: '1 1' },
        { scale: '1.35 .8', offset: .3 },
        { scale: '.72 1.12', offset: .58 },
        { scale: '1.07 .97', offset: .8 },
        { scale: '1 1' },
      ], { id: 'squash', duration: 480, easing: 'ease-out' });
    });
  });
}
```

**Pièges** : `translate` et `scale` sont deux propriétés séparées exprès ; les fusionner dans `transform` ferait s'écraser les deux animations. Si l'enregistrement serveur échoue, remettre `aria-checked` à sa valeur et afficher l'erreur.
