# 39. Triangle de lecture centré

**Essayer** : décoche la règle et regarde le vide de chaque côté.

**Tags** : icône, mise en page

**Quand** : bouton lecture d'une vidéo ou d'un son, flèche ou chevron dans un rond.

**À dire à Claude** : « play décalé vers la droite, centrage optique ».

**Règle** : un triangle placé exactement au milieu paraît trop à gauche, car sa masse est du côté du trait vertical. Le décaler vers la pointe d'un sixième de sa largeur : ses trois pointes sont alors à la même distance du bord.

```html
<div class="demo-essai"><label class="demo-regle"><input type="checkbox" checked> Règle appliquée</label>
  <div class="demo-lecteur"><button class="fx-lecture fx-focus" type="button" data-classe="fx-lecture" aria-label="Lire"><svg viewBox="0 0 26 30" aria-hidden="true"><path d="M0 0v30l26-15z"/></svg></button><i></i></div>
</div>
```

```css
.fx-lecture svg { translate: 16.67% 0; } /* un sixième de la largeur du triangle */
```

```css demo
.demo-lecteur { position: relative; display: grid; place-items: center; height: 206px; border-radius: 16px; background: linear-gradient(150deg, #35506e, #16202c); }
.demo-lecteur button { display: grid; place-items: center; width: 132px; height: 132px; border: 0; border-radius: 50%; background: #fff; color: #16181d; cursor: pointer; } .demo-lecteur svg { width: 58px; overflow: visible; fill: currentColor; transition: translate .25s cubic-bezier(.22, 1, .36, 1); }
.demo-lecteur i { position: absolute; width: 67px; height: 67px; border: 1.5px dashed #e0218a; border-radius: 50%; pointer-events: none; }
```

**Pièges** : pas pour l'icône pause, déjà symétrique : retirer le décalage au changement d'icône, sinon elle saute. Beaucoup de jeux d'icônes ont déjà ce décalage dans le dessin : vérifier avant d'en ajouter un. Avec un triangle à coins arrondis, un peu moins suffit.
