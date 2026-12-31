# 28. Enlever l'air d'IA

**Essayer** : décoche la règle pour revoir la version « générée ».

**Tags** : mise en page, couleur

**Quand** : un écran marche mais ressemble à tous les autres : violet dégradé, émojis partout, « Bon retour ! », pastilles, chiffres criards. En anglais on parle de « slop ».

**Règle** : corriger dans cet ordre, sur tout l'écran, une couche à la fois : 1. espaces, sur une grille ; 2. couleurs, un gris neutre et un seul accent ; 3. icônes, un seul jeu au trait à la place des émojis ; 4. mots, le contexte à la place du bonjour, jamais de point d'exclamation ; 5. police, deux graisses et peu de tailles ; 6. un seul élément riche, le reste se tait.

**Les mots avant et après** : « Welcome back! 👋 » devient « Octobre 2026 » ; « +12 %!! 🔥 » devient « +12 % sur un mois » ; « Search anything… » devient « Rechercher » ; « 18 👤 » devient « 18 ».

**Page produit** : même travail. Retirer les cartes qui n'apprennent rien, agrandir le produit, simplifier le titre, poser le prix près de l'image, ne garder qu'un bouton. Résultat dans AFFICHAGE-10.

**Origine** : la mode « unslop » lancée par Damir Sokolovsky. Son skill complet est décrit dans SKILL-01 ; cette fiche en est un résumé avec un exemple original.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <section class="demo-avant demo-slop"><h4>Bon retour, Léa ! 👋</h4><div><p>💰 PAYÉ CE MOIS</p><b>48 210 €</b><span>🔥 +12 % !!</span></div><button type="button">🚀 Voir les détails ✨</button></section>
  <section class="demo-apres fx-calme"><h4>Octobre <span>2026</span></h4><div><p>Payé ce mois-ci</p><b>48 210 €</b><span><em>+12 %</em> sur un mois</span><svg viewBox="0 0 240 46" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40C30 38 40 28 66 30s36 8 60-4 34-4 54-12 34-8 60-10"/></svg></div><button type="button">Voir les détails</button></section>
</div>
```

```css
.fx-calme { --page: #161718; --tuile: #1f2122; --trait: rgb(255 255 255 / .09); --encre: #f1f2f2; --doux: #a5a9ab; --accent: #6fd39b; background: var(--page); color: var(--encre); }
.fx-calme h4 { font-size: 22px; font-weight: 500; } .fx-calme h4 span, .fx-calme p, .fx-calme div > span { color: var(--doux); font-weight: 400; }
.fx-calme div { border: 1px solid var(--trait); background: var(--tuile); }
.fx-calme b { font-size: 30px; font-weight: 500; font-variant-numeric: tabular-nums; }
.fx-calme em { color: var(--accent); font-style: normal; }
.fx-calme path { fill: none; stroke: var(--accent); stroke-width: 2; vector-effect: non-scaling-stroke; }
.fx-calme button { background: var(--encre); color: var(--page); font-weight: 500; }
```

```js
// Première passe automatique : les émojis, exclamations doublées et dégradés à examiner un par un.
function signesIA(racine = document.body) {
  return [...racine.querySelectorAll('*')].flatMap(el => {
    const texte = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(''), signes = [];
    if (/\p{Extended_Pictographic}/u.test(texte)) signes.push('émoji');
    if (/!\s*!|!$/.test(texte.trim())) signes.push('exclamation');
    if (getComputedStyle(el).backgroundImage.includes('gradient')) signes.push('dégradé');
    if (parseInt(getComputedStyle(el).fontWeight) >= 800 && texte.trim()) signes.push('graisse');
    return signes.length ? [{ el, signes }] : [];
  });
}
```

```css demo
.demo-essai > section { display: grid; gap: 8px; height: 214px; align-content: center; padding: 12px; border-radius: 18px; } section h4, section p { margin: 0; } section h4 { line-height: 1.1; } section div { display: grid; padding: 8px 14px; line-height: 1.3; border-radius: 12px; } section button { min-height: 40px; border: 0; border-radius: 10px; font: inherit; } section svg { width: 100%; height: 18px; }
section.demo-avant, section.demo-apres { font-size: 14px; }
.demo-slop { background: linear-gradient(135deg, #3a0ca3, #7b2ff7 60%, #c04bf5); color: #fff; } .demo-slop h4 { font-size: 21px; font-weight: 900; } .demo-slop div { background: #ffffff26; border: 1px solid #ffffff80; box-shadow: 0 0 24px #d28bff; } .demo-slop p { font-size: 13px; font-weight: 800; letter-spacing: .08em; } .demo-slop b { font-size: 30px; font-weight: 900; } .demo-slop button { border-radius: 99px; background: linear-gradient(90deg, #4361ee, #f72585); color: #fff; font-weight: 800; box-shadow: 0 0 20px #f72585; }
```

**Pièges** : ne pas remplacer une recette par une autre : le fond noir et l'accent vert d'ici ne sont qu'un exemple, partir du métier et de la marque du projet. Garder le contenu, les fonctions et leur ordre. Si l'écran est déjà bien dessiné, corriger seulement ce qui dépasse, et demander l'accord avant de changer de direction.
