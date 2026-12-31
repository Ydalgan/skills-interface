# 20. Un chiffre, quatre tailles

**Essayer** : décoche la règle et cherche combien de temps il reste.

**Tags** : texte, mise en page

**Quand** : fiche de suivi, tableau de bord, billet, page de détail. Demander « rends ça joli » ne dit rien ; demander une hiérarchie et une échelle de tailles donne un résultat précis.

**Règle** : une seule information en très grand, celle que l'on vient chercher. Quatre tailles de texte pour toute la page, avec de vrais écarts. Dans la vidéo : 72 pour la vedette, 28 pour les repères, 16 pour le texte, 14 pour les détails, à la place de douze tailles.

**Détail qui compte** : les unités (h, min, km/h) sont plus petites et plus claires que le nombre.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <article class="fx-echelle demo-boite" data-classe="fx-echelle">
    <p class="t-texte">Arrivée à Lyon dans</p><p class="t-vedette">1<small>h</small> 24<small>min</small></p>
    <div><p><b class="t-repere">PAR</b><span class="t-detail">14:30</span></p><p><b class="t-repere">LYO</b><span class="t-detail">16:32</span></p></div>
    <p class="t-texte ligne"><span>Voiture</span><span>8, place 41</span></p>
  </article>
</div>
```

```css
.fx-echelle { --vedette: clamp(48px, 20vw, 72px); --repere: 28px; --texte: 16px; --detail: 14px; }
.fx-echelle .t-vedette { font-size: var(--vedette); font-weight: 600; line-height: 1; letter-spacing: -.04em; font-variant-numeric: tabular-nums; }
.fx-echelle .t-vedette small { margin-left: .06em; color: #5b616c; font-size: .42em; font-weight: 500; letter-spacing: 0; }
.fx-echelle .t-repere { font-size: var(--repere); font-weight: 600; line-height: 1.1; }
.fx-echelle .t-texte { font-size: var(--texte); }
.fx-echelle .t-detail { color: #5b616c; font-size: var(--detail); }
```

```css demo
.demo-essai article { display: grid; gap: 8px; height: 206px; align-content: center; } article p { margin: 0; font-size: 17px; } article small, article b { font-size: 17px; font-weight: 600; }
article > div, article .ligne { display: flex; justify-content: space-between; } article > div > p { display: grid; } article > div > p:last-child { text-align: right; } article .t-detail { font-size: 15px; }
```

**Pièges** : si deux chiffres se disputent la vedette, c'est que la page a deux sujets. Vérifier avec REGLE-02 que la vedette ressort. Laisser la vedette rétrécir sur un petit écran plutôt que passer à la ligne.
