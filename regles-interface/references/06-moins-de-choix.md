# 06. Moins de choix

**Essayer** : ouvre « Plus » dans le menu de droite.

**Tags** : menu, navigation

**Quand** : menu, barre d'actions ou page de choix qui dépasse cinq éléments. C'est la loi de Hick : plus il y a d'options, plus la décision est lente.

**Règle** : montrer les trois actions les plus utilisées et ranger le reste derrière « Plus ». Une action dangereuse vient en dernier, séparée.

**Pour des réglages** : même idée, sous le nom de « progressive disclosure ». Montrer d'abord ceux que presque tout le monde touche (luminosité, recadrer, filtres), et ouvrir les autres avec « Plus de réglages ». Le bouton reste au même endroit une fois ouvert.

```html
<div class="demo-duo fx-hick">
  <div><b>Huit choix</b><ul><li>Dupliquer</li><li>Renommer</li><li>Déplacer</li><li>Partager</li><li>Exporter</li><li>Archiver</li><li>Épingler</li><li>Supprimer</li></ul></div>
  <div><b>Trois choix</b><ul><li>Partager</li><li>Exporter</li><li>Renommer</li></ul>
    <details class="fx-plus"><summary>Plus</summary><ul><li>Dupliquer</li><li>Déplacer</li><li>Archiver</li><li>Supprimer</li></ul></details></div>
</div>
```

```css
.fx-plus summary { padding: 6px 0; font-weight: 600; cursor: pointer; }
```

```css demo
.fx-hick > div { gap: 4px; min-height: 236px; }
.fx-hick ul { margin: 0; padding: 0; list-style: none; }
.fx-hick li { height: 24px; line-height: 24px; }
.fx-hick > div:last-child > ul li { height: 32px; line-height: 32px; font-size: 16px; }
```

```js
// Pour choisir les trois premières sur des faits : compter les usages, sur l'appareil.
function compterUsage(action) {
  try {
    const usages = JSON.parse(localStorage.getItem('usages') ?? '{}');
    usages[action] = (usages[action] ?? 0) + 1;
    localStorage.setItem('usages', JSON.stringify(usages));
    return Object.entries(usages).sort((a, b) => b[1] - a[1]).map(([nom]) => nom);
  } catch { return []; } // stockage refusé : l'ordre par défaut reste
}
```

**Pièges** : ne pas changer l'ordre du menu tout seul : l'habitude de l'emplacement compte plus que le nombre. Une liste connue et triée (pays, clients) n'est pas concernée : y mettre une recherche. Ne jamais cacher une action indispensable.
