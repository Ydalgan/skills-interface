# 17. Escalier

**Essayer** : survole les marches, ou touche-les.

**Tags** : haut de page, mise en page

**Quand** : haut de page d'un service en ligne, d'un logiciel, d'une agence : un message, un bouton, rien à montrer en photo.

**À dire à Claude** : « stepped hero », le haut de page en escalier, avec le titre au creux.

**Reconnaître** : fond noir, blocs de même largeur qui descendent vers le centre et remontent. Seule l'arête du haut de chaque bloc prend la lumière. Le titre et le bouton tiennent dans le vide, une ligne de logos ferme le bas.

**Origine** : une vidéo sur les hauts de page qui sortent de l'ordinaire. Texte, marque et code originaux ; la marche qui s'allume au passage est un ajout.

```html
<div class="tb tb-escalier">
  <header><b>Palier</b><span>Offres</span><span>Aide</span></header>
  <div class="tb-escalier__marches" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
  <section><h2>Décidez au bon moment, pas après</h2><button type="button">Essayer Palier</button></section>
  <footer><span>Mercier</span><span>Atelier Nord</span><span>Lune &amp; Fils</span></footer>
</div>
```

```css
.tb-escalier { position: relative; display: flex; flex-direction: column; align-items: center; padding: 0 18px; background: #050506; color: #fff; overflow: hidden; }
.tb-escalier header, .tb-escalier footer { position: relative; display: flex; align-items: center; gap: 18px; width: 100%; } .tb-escalier header { min-height: 40px; } .tb-escalier header b { margin-right: auto; font-size: 16px; } .tb-escalier footer { justify-content: center; gap: clamp(14px, 6cqw, 48px); margin-top: auto; padding-bottom: 12px; color: #a3a3ac; font-weight: 700; white-space: nowrap; }
.tb-escalier section { position: relative; display: grid; justify-items: center; gap: 14px; width: min(52%, 420px); margin-top: 10px; text-align: center; pointer-events: none; } .tb-escalier h2 { font-size: clamp(20px, 5.2cqw, 36px); font-weight: 600; line-height: 1.1; letter-spacing: -.02em; text-wrap: balance; }
.tb-escalier section button { min-height: 44px; padding: 0 18px; border-radius: 99px; background: #fff; color: #050506; font-weight: 700; pointer-events: auto; }
.tb-escalier__marches { position: absolute; inset: 40px 0 0; display: flex; } .tb-escalier__marches i { flex: 1; align-self: flex-end; height: calc(94% - var(--n) * 17%); border-top: 2px solid #ffffffa6; border-left: 1px solid #ffffff14; background: linear-gradient(#1c1c21, #0a0a0c 45%, #050506); transition: background .5s, border-color .5s; } .tb-escalier__marches i:hover { border-top-color: #fff; background: linear-gradient(#5b4ee0, #17153a 45%, #050506); transition-duration: .1s; }
.tb-escalier__marches i:is(:nth-child(1), :nth-child(9)) { --n: 0; } .tb-escalier__marches i:is(:nth-child(2), :nth-child(8)) { --n: 1; } .tb-escalier__marches i:is(:nth-child(3), :nth-child(7)) { --n: 3; } .tb-escalier__marches i:is(:nth-child(4), :nth-child(6)) { --n: 3.7; } .tb-escalier__marches i:nth-child(5) { --n: 4.3; }
```

**Pièges** : le titre doit tenir dans le creux : huit mots au plus, et vérifier sur téléphone. Noms de clients seulement avec leur accord, et seulement s'ils sont vrais.
