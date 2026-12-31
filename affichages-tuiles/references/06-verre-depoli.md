# 06. Glassmorphism

**Essayer** : règle l'épaisseur du verre avec le curseur.

**Tags** : tableau de bord, verre

**Quand** : on veut garder un fond coloré ou une photo visible derrière plusieurs tuiles, page d'accueil, lecteur de musique, écran d'accueil d'une appli.

**Reconnaître** : tuiles translucides qui floutent ce qui passe derrière, un filet clair sur le bord du haut, de grands arrondis. Le verre est sombre et le texte blanc : il reste lisible même quand le fond change.

**À dire à Claude** : « glassmorphism », ou « verre dépoli ». Pour les lignes en verre, la vitre striée, voir AFFICHAGE-13 ; pour une vitre claire qui dévie des volumes en 3D, AFFICHAGE-15.

**Origine** : ajout de la bibliothèque, il ne vient pas du panneau mural.

```html
<div class="tb tb-verre">
  <section class="tu"><p class="tu-grand">10:42</p><p class="tu-doux tu-coupe">Sam. 26 décembre</p></section>
  <section class="tu"><div class="tu-ligne"><svg class="tu-picto" viewBox="0 0 64 64" aria-hidden="true"><circle cx="25" cy="25" r="12" fill="var(--soleil)"/><path d="M20 52a11 11 0 0 1-1-22 16 16 0 0 1 30-3 12.5 12.5 0 0 1 1 25Z" fill="var(--nuage)"/></svg><b class="tu-moyen">6°</b></div><p class="tu-doux tu-coupe">Paris, éclaircies</p></section>
  <section class="tu"><p class="tu-doux">Prochain</p><b class="tu-texte tu-coupe">Déjeuner</b><p class="tu-doux">12:30</p></section>
  <section class="tu"><label class="tu-texte" for="verre">Verre</label><input id="verre" type="range" min="35" max="85" value="45"></section>
</div>
```

```css
.tb-verre {
  --voile: 45%; --encre: #fff; --doux: #e3e8f2; --nuage: #fff; --rayon: 22px;
  --page: radial-gradient(circle at 18% 22%, #d9632f 0 17%, transparent 17.5%), radial-gradient(circle at 78% 74%, #1c8f8a 0 24%, transparent 24.5%), linear-gradient(140deg, #6b2f7d, #23367f);
  --tuile: color-mix(in srgb, #0d1222 var(--voile), transparent);
}
.tb-verre .tu { border: 1px solid #ffffff24; border-top-color: #ffffff59; -webkit-backdrop-filter: blur(14px) saturate(1.4); backdrop-filter: blur(14px) saturate(1.4); }
.tb-verre input { width: 100%; height: 44px; margin: 0; accent-color: #fff; }
@media (prefers-reduced-transparency: reduce) { .tb-verre { --voile: 92% !important; } }
```

```js
function initVerre(root = document) {
  root.querySelectorAll('.tb-verre').forEach(p => p.querySelector('input')?.addEventListener('input', e => p.style.setProperty('--voile', e.target.value + '%')));
}
```

**Pièges** : sans rien derrière, le verre n'a aucun intérêt : prendre un autre affichage. Le flou coûte cher : pas plus de six tuiles, et pas sur une vieille tablette. Le voile de 35 % ne convient qu'à un fond aux couleurs soutenues : derrière une photo claire ou du blanc, monter à 70 %. Un parent avec `overflow: hidden` et des coins arrondis peut supprimer le flou dans Safari : le vérifier.
