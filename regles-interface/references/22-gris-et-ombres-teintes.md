# 22. Gris et ombres teintés

**Essayer** : décoche la règle et regarde le bouton et l'ombre.

**Tags** : couleur

**Quand** : fond coloré, page à dominante chaude ou froide, carte posée sur une couleur. Des gris de familles différentes sur la même page sont un signe courant d'interface faite par l'IA.

**Règle** : tirer tous les gris de la même teinte que le fond, très peu saturés. Une ombre prend la couleur du fond en plus foncé : une ombre grise paraît sale sur de la couleur.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <div class="demo-fond"><article class="fx-teinte" data-classe="fx-teinte"><h4>Clémentines</h4><p>1,4 kg · 6,80 €</p><button type="button">Commander</button></article></div>
</div>
```

```css
.fx-teinte {
  --teinte: 48; /* celle du fond, en oklch */
  --papier: oklch(98% .012 var(--teinte)); --nuance: oklch(92% .025 var(--teinte)); --doux: oklch(45% .035 var(--teinte)); --encre: oklch(24% .03 var(--teinte));
  background: var(--papier); color: var(--encre);
  box-shadow: 0 2px 4px oklch(42% .13 var(--teinte) / .3), 0 14px 26px -8px oklch(42% .13 var(--teinte) / .55);
}
.fx-teinte p { color: var(--doux); }
.fx-teinte button { background: var(--nuance); color: var(--encre); }
```

```css demo
.demo-fond { display: grid; place-items: center; height: 206px; border-radius: 16px; background: #f08a2c; }
article { width: 230px; padding: 18px; border-radius: 16px; } article h4 { margin: 0; font-size: 20px; } article p { margin: 2px 0 14px; } article button { width: 100%; min-height: 44px; border: 0; border-radius: 10px; font: inherit; font-size: 14px; font-weight: 600; }
article:not(.fx-teinte) { background: #f4f6fb; color: #111827; box-shadow: 0 14px 22px -4px rgb(70 75 85 / .75); } article:not(.fx-teinte) p { color: #64748b; } article:not(.fx-teinte) button { background: #d3dff2; }
```

**Pièges** : rester discret, au-dessus de 0,04 de saturation le « gris » devient une couleur. Vérifier le contraste du texte doux : 4,5 au minimum. Sur fond sombre, l'ombre se voit mal : séparer par une surface un peu plus claire.
