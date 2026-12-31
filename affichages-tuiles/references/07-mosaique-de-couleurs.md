# 07. Mosaïque de couleurs

**Essayer** : touche une tuile pour changer sa couleur.

**Tags** : tableau de bord, couleur

**Quand** : menu d'accueil, appli pour enfants ou grand public, peu de tuiles (quatre à huit) que l'on doit retrouver d'un coup d'œil.

**Reconnaître** : chaque tuile a sa couleur pleine, très arrondie, sans bordure ni ombre, sur un fond neutre. Chaque couleur est livrée avec son encre, claire ou foncée.

**Origine** : ajout de la bibliothèque, il ne vient pas du panneau mural.

```html
<div class="tb tb-mosaique">
  <button class="tu" type="button" data-couleur="jaune"><span class="tu-grand">10:42</span><span class="tu-doux tu-coupe">Sam. 26 décembre</span></button>
  <button class="tu" type="button" data-couleur="bleu"><span class="tu-doux">Paris</span><b class="tu-moyen">6°</b><span class="tu-doux tu-coupe">Éclaircies</span></button>
  <button class="tu" type="button" data-couleur="vert"><span class="tu-doux">Courses</span><b class="tu-moyen">4</b><span class="tu-doux tu-coupe">à acheter</span></button>
  <button class="tu" type="button" data-couleur="corail"><span class="tu-doux">12:30</span><b class="tb-mosaique__titre">Déjeuner chez Mamie</b></button>
</div>
```

```css
.tb-mosaique { --page: #f0f1f4; --rayon: 26px; --marge: 14px; }
.tb-mosaique .tu { --doux: currentColor; padding: var(--marge); border-radius: var(--rayon); background: var(--tuile); color: var(--encre); transition: background-color .25s, color .25s; }
.tb-mosaique [data-couleur=jaune] { --tuile: #ffd23f; --encre: #2b2200; }
.tb-mosaique [data-couleur=bleu] { --tuile: #1f56c9; --encre: #fff; }
.tb-mosaique [data-couleur=vert] { --tuile: #0a716b; --encre: #fff; }
.tb-mosaique [data-couleur=corail] { --tuile: #ff8a6b; --encre: #2e0e05; }
.tb-mosaique [data-couleur=lilas] { --tuile: #cdbbff; --encre: #20124a; }
.tb-mosaique [data-couleur=marine] { --tuile: #14213a; --encre: #fff; }
.tb-mosaique .tu-doux { font-weight: 600; }
.tb-mosaique__titre { font-size: clamp(18px, 19cqh, 34px); font-weight: 750; line-height: 1.1; letter-spacing: -.01em; }
@media (prefers-reduced-motion: reduce) { .tb-mosaique .tu { transition: none; } }
```

```js
function initMosaique(root = document) {
  const couleurs = ['jaune', 'bleu', 'vert', 'corail', 'lilas', 'marine'];
  root.querySelectorAll('.tb-mosaique .tu').forEach(t => t.addEventListener('click', () => {
    const prises = [...t.parentElement.children].map(x => x.dataset.couleur); // on saute celles des voisines
    let i = couleurs.indexOf(t.dataset.couleur);
    do i = (i + 1) % couleurs.length; while (prises.includes(couleurs[i]) && prises.length < couleurs.length);
    t.dataset.couleur = couleurs[i];
  }));
}
```

**Pièges** : une couleur est attachée à un sujet et n'en change plus, sinon elle n'aide personne à s'y retrouver. Changer la couleur au toucher sert à l'essai. Aucune action principale ne ressort dans une mosaïque : si la page en a une, choisir un autre affichage (REGLE-01). Un message d'erreur doit rester reconnaissable à côté d'une tuile corail.
