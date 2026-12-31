# 26. Lisible par tous

**Essayer** : décoche la règle, puis lis le code et trouve ce qui est urgent.

**Tags** : texte, accessibilité

**Quand** : factures, codes d'accès, alertes, formulaires : partout où une erreur de lecture coûte quelque chose.

**Règle** : zéro barré dans les codes, pour ne pas le confondre avec la lettre O. Jamais de texte fin en petite taille. Une urgence s'écrit en toutes lettres et l'action change aussi, car tout le monde ne voit pas le rouge. Le contour du champ actif reste visible au clavier.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <div class="demo-boite fx-lisible" data-classe="fx-lisible">
    <p><small>Code d'accès</small><code>B0O-080</code></p>
    <p class="fx-lisible__echeance"><span class="demo-avant">Échéance 9 août</span><b class="demo-apres">⚠ En retard depuis le 9 août</b></p>
    <button type="button"><span class="demo-avant">Payer</span><span class="demo-apres">Payer maintenant</span></button>
    <small>Livraison offerte dès 40 €</small>
  </div>
</div>
```

```css
.fx-lisible code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-variant-numeric: slashed-zero; }
.fx-lisible small { font-size: 14px; font-weight: 450; color: #51565f; }
.fx-lisible__echeance { color: #b3261e; }
.fx-lisible :focus-visible { outline: 3px solid #1f66c1; outline-offset: 2px; }
```

```css demo
.demo-essai .demo-boite { display: grid; gap: 10px; height: 212px; align-content: center; } .demo-boite p { margin: 0; } .demo-boite p small { display: block; } .demo-boite code { font-size: 32px; font-weight: 600; }
.demo-boite button { min-height: 44px; border: 0; border-radius: 10px; background: #4a2a9c; color: #fff; font: inherit; font-weight: 600; }
.demo-boite:not(.fx-lisible) code { font-family: "Helvetica Neue", Arial, sans-serif; } .demo-boite:not(.fx-lisible) small { font-size: 13px; font-weight: 200; color: #82868e; } .demo-boite:not(.fx-lisible) .fx-lisible__echeance { color: #d33a30; } .demo-boite:not(.fx-lisible) button { background: #ece8f7; color: #4a2a9c; outline: 0; }
```

**Pièges** : `slashed-zero` ne marche que si la police le prévoit : Menlo et Consolas barrent ou pointent déjà le zéro. Mieux encore, ne pas utiliser 0, O, 1 et l dans les codes que l'on crée. Pour retirer le contour au clic sans le perdre au clavier, utiliser `:focus-visible`.
