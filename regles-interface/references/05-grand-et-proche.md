# 05. Grand et proche

**Essayer** : ferme les deux messages et compare les temps.

**Tags** : bouton, tactile

**Quand** : placer l'action principale d'une fenêtre, d'une carte ou d'un écran de téléphone. C'est la loi de Fitts : plus une cible est grande et proche, plus vite on l'atteint.

**Règle** : au moins 44 px de haut pour ce qui se touche, l'action principale en pleine largeur sur téléphone et en bas, près du pouce. Une petite croix peut rester, mais jamais comme seule sortie.

```html
<div class="fx-fitts demo-duo">
  <div><b>Bienvenue</b><button class="fx-fitts__croix" type="button" aria-label="Fermer">✕</button><p>Ton espace est prêt.</p><output></output></div>
  <div><b>Bienvenue</b><p>Ton espace est prêt.</p><button class="fx-fitts__ok fx-focus" type="button">J'ai compris</button><output></output></div>
</div>
```

```css
.fx-fitts__ok { width: 100%; min-height: 48px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
/* Petite icône, grande cible : la zone invisible déborde du dessin. */
.fx-cible { position: relative; }
.fx-cible::after { content: ""; position: absolute; top: 50%; left: 50%; width: max(100%, 44px); height: max(100%, 44px); translate: -50% -50%; }
```

```css demo
.fx-fitts > div { position: relative; }
.fx-fitts p { margin: 0; }
.fx-fitts__croix { position: absolute; right: 8px; top: 8px; width: 14px; height: 14px; padding: 0; border: 0; background: none; color: #777; font-size: 10px; line-height: 1; cursor: pointer; }
.fx-fitts output { align-self: end; font-weight: 600; }
```

```js
function initFitts(root = document) {
  root.querySelectorAll('.fx-fitts > div').forEach(boite => {
    let debut = 0;
    boite.addEventListener('pointerenter', () => { debut = performance.now(); });
    boite.querySelector('button').addEventListener('click', () => {
      boite.querySelector('output').textContent = debut ? `Fermé en ${((performance.now() - debut) / 1000).toLocaleString('fr', { maximumFractionDigits: 1 })} s` : 'Fermé';
    });
  });
}
```

**Pièges** : ne pas agrandir ni rapprocher une action dangereuse : « Supprimer » s'éloigne de « Enregistrer ». Deux zones de 44 px ne doivent pas se chevaucher. Le minimum officiel d'accessibilité est de 24 px (WCAG 2.2) ; 44 px est la cible confortable au doigt.
