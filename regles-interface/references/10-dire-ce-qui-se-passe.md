# 10. Dire ce qui se passe

**Essayer** : lance la recherche et compare les deux attentes. Elles durent le même temps.

**Tags** : chargement, texte

**Quand** : une attente de plus d'une seconde : import, comparaison, génération, export.

**Règle** : nommer l'étape en cours (« Comparaison des prix… ») plutôt qu'écrire « Chargement… ». Si l'avancement est connu, faire accélérer la barre vers la fin : à durée égale, elle paraît plus rapide qu'une barre régulière. Terminer par le résultat, pas par « Terminé ».

**Mesuré dans la vidéo** : quand la barre régulière est à 48 %, l'autre est à 3 % ; à 82 %, elle est à 42 % ; elles finissent ensemble. La courbe d'ici est plus douce, pour ne pas sembler bloquée au départ.

```html
<div class="fx-etapes demo-boite">
  <div><p>Chargement…</p><progress max="100" value="0" aria-label="Attente sans explication"></progress></div>
  <div><p role="status">Prêt</p><progress max="100" value="0" aria-label="Attente expliquée"></progress></div>
  <button class="fx-focus" type="button">Rechercher un vol</button>
</div>
```

```css
progress { width: 100%; height: 8px; border: 0; border-radius: 99px; overflow: hidden; background: #dfe3e9; appearance: none; }
progress::-webkit-progress-bar { background: #dfe3e9; }
progress::-webkit-progress-value { background: #1f66c1; }
progress::-moz-progress-bar { background: #1f66c1; }
```

```js
// Part réelle de 0 à 1 → largeur affichée. Même départ, même arrivée, fin plus rapide.
const avancementAffiche = part => part ** 1.8 * 100;
// etapes : [[texte, tâche], …]. Le texte change quand l'étape commence vraiment.
async function suivreEtapes(etapes, dire) {
  for (const [texte, tache] of etapes) { dire(texte); await tache(); }
}
```

```css demo
.fx-etapes { display: grid; gap: 16px; width: min(290px, 100%); } .fx-etapes p { margin: 0 0 6px; }
.fx-etapes button { min-height: 44px; border: 0; border-radius: 10px; background: #16181d; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
.fx-etapes button:disabled { opacity: .5; }
```

```js demo
(() => {
  const el = document.querySelector('.fx-etapes'), [regulier, accelere] = el.querySelectorAll('progress'), statut = el.querySelector('[role=status]'), bouton = el.querySelector('button');
  const attendre = ms => () => new Promise(r => setTimeout(r, ms));
  bouton.addEventListener('click', async () => {
    bouton.disabled = true;
    const debut = performance.now();
    (function dessiner() { const p = Math.min(1, (performance.now() - debut) / 3600); regulier.value = p * 100; accelere.value = avancementAffiche(p); if (p < 1) requestAnimationFrame(dessiner); })();
    await suivreEtapes([['Recherche des vols…', attendre(1300)], ['Comparaison des prix…', attendre(1500)], ['Vérification des places…', attendre(800)]], t => { statut.textContent = t; });
    statut.textContent = '✓ Meilleur prix : 84 €';
    bouton.disabled = false;
  });
})();
```

**Pièges** : les étapes doivent être vraies, pas un défilé de phrases inventées. Ne pas afficher de pourcentage à côté d'une barre accélérée, il serait faux. Sans avancement connu, garder le texte et une barre sans valeur.
