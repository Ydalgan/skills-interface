# 00. Socle commun

La base de toutes les tuiles. Un affichage ne fait que redonner une valeur à ces variables, puis ajouter ses quelques traits propres : c'est ce qui permet d'en changer sans toucher au contenu.

`.tb` est la page, `.tu` une tuile. Chaque tuile est un conteneur : ses chiffres grandissent avec elle, pas avec l'écran.

```css
.tb {
  --page: #e9edf0; --tuile: #fff; --encre: #0d1b26; --doux: #51616e; --trait: #d5dde3; --accent: #1767a8;
  --soleil: #ffc21a; --nuage: #a9bccb;
  --rayon: 12px; --ecart: 10px; --marge: 12px;
  display: grid; grid-template: repeat(2, minmax(0, 1fr)) / repeat(2, minmax(0, 1fr)); gap: var(--ecart);
  width: 100%; height: 100%; padding: var(--ecart); background: var(--page); color: var(--encre);
  font-family: Archivo, Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 14px; line-height: 1.25;
}
.tb, .tb * { box-sizing: border-box; }
.tb * { min-width: 0; margin: 0; }
.tb button { padding: 0; border: 0; background: none; color: inherit; font: inherit; text-align: inherit; cursor: pointer; }
.tb :focus-visible { outline: 3px solid currentColor; outline-offset: -3px; }
.tu { container-type: size; position: relative; display: grid; align-content: center; gap: 4px; padding: var(--marge); border-radius: var(--rayon); background: var(--tuile); overflow: hidden; }
.tu-grand { display: block; font-size: min(37cqw, 62cqh); font-weight: 800; line-height: .9; letter-spacing: -.04em; font-variant-numeric: tabular-nums; }
.tu-moyen { display: block; font-size: clamp(28px, 34cqh, 64px); font-weight: 800; line-height: 1; letter-spacing: -.03em; font-variant-numeric: tabular-nums; }
.tu-texte { display: block; font-size: clamp(14px, 12cqh, 22px); font-weight: 600; }
.tu-doux { display: block; color: var(--doux); font-size: clamp(13px, 11cqh, 20px); }
.tu-coupe { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.tu-ligne { display: flex; align-items: center; gap: 10px; }
.tu-picto { flex: none; width: clamp(36px, 42cqh, 84px); aspect-ratio: 1; }
```

```css demo
.stage { place-items: stretch; align-content: stretch; padding: 0; }
```
