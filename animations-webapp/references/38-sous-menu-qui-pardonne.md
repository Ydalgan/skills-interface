# 38. Sous-menu qui pardonne

**Essayer** : ouvre « Automatiser », puis va en diagonale vers « Modèles » en passant sur les autres lignes.

**Tags** : menu, navigation

**Quand** : sous-menu, barre de navigation à volets, carte qui s'ouvre au survol. Sans cela, la souris effleure la ligne voisine en chemin et le sous-menu se ferme sous les yeux de l'utilisateur.

**Mouvement** : à chaque déplacement, relier la position précédente de la souris aux quatre coins du sous-menu. Tant que la souris avance dans cette zone, rien d'autre ne réagit. Dès qu'elle s'en écarte, la ligne survolée répond sans délai. Si elle s'arrête dans la zone, la ligne se réveille après 50 ms.

**Pourquoi pas les solutions habituelles** : fermer avec 500 ms de retard rend tout le menu lent. Le « triangle » vers les deux coins les plus proches laisse des lignes mortes et rate les panneaux placés ailleurs. Les quatre coins marchent où que le menu s'ouvre.

```html
<ul class="fx-sous" aria-label="Produits">
  <li><button type="button" aria-expanded="false">Analyser</button><ul><li><a href="#">Rapports</a></li><li><a href="#">Objectifs</a></li></ul></li>
  <li><button type="button" aria-expanded="false">Automatiser</button><ul><li><a href="#">Scénarios</a></li><li><a href="#">Horaires</a></li><li><a href="#">Validations</a></li><li><a href="#">Déclencheurs</a></li><li><a href="#">Modèles</a></li></ul></li>
  <li><button type="button" aria-expanded="false">Connecter</button><ul><li><a href="#">Agenda</a></li><li><a href="#">Messagerie</a></li></ul></li>
  <li><button type="button" aria-expanded="false">Sécuriser</button><ul><li><a href="#">Accès</a></li><li><a href="#">Journal</a></li></ul></li>
  <li><button type="button" aria-expanded="false">Partager</button><ul><li><a href="#">Équipe</a></li><li><a href="#">Lien public</a></li></ul></li>
</ul>
```

```css
.fx-sous, .fx-sous ul { width: 136px; margin: 0; padding: 6px; border-radius: 14px; background: #fff; color: #16181d; list-style: none; font-size: 15px; }
.fx-sous { position: relative; }
.fx-sous ul { position: absolute; top: 0; left: calc(100% + 6px); visibility: hidden; opacity: 0; }
.fx-sous .est-ouvert > ul { visibility: visible; opacity: 1; transition: opacity .12s; }
.fx-sous :is(button, a) { display: flex; align-items: center; justify-content: space-between; width: 100%; min-height: 40px; padding: 0 10px; border: 0; border-radius: 8px; background: none; color: inherit; font: inherit; text-decoration: none; cursor: pointer; }
.fx-sous button::after { content: "›"; }
.fx-sous .est-ouvert > button, .fx-sous a:is(:hover, :focus-visible) { background: #e8ebf0; }
.fx-sous :focus-visible { outline: 2px solid var(--fx-focus); outline-offset: -2px; }
```

```js
// Vrai si p se trouve entre le point de départ et le rectangle : un des triangles départ, coin, coin le contient.
function versLeCadre(depart, p, r) {
  const coins = [[r.left, r.top], [r.right, r.top], [r.right, r.bottom], [r.left, r.bottom]];
  const cote = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  const dedans = (a, b, c) => { const s = [cote(a, b, p), cote(b, c, p), cote(c, a, p)]; return s.every(x => x >= 0) || s.every(x => x <= 0); };
  return coins.some((a, i) => coins.slice(i + 1).some(b => dedans(depart, a, b)));
}
function initSousMenu(root = document) {
  root.querySelectorAll('.fx-sous').forEach(menu => {
    const lignes = [...menu.children];
    let ouvert = null, avant = null, minuterie;
    const ouvrir = li => {
      clearTimeout(minuterie);
      if (li === ouvert) return;
      ouvert?.classList.remove('est-ouvert'); ouvert?.firstElementChild.setAttribute('aria-expanded', 'false');
      ouvert = li;
      li?.classList.add('est-ouvert'); li?.firstElementChild.setAttribute('aria-expanded', 'true');
    };
    document.addEventListener('pointermove', e => {
      if (e.pointerType === 'touch') return;
      const p = [e.clientX, e.clientY], li = lignes.find(l => l.contains(e.target)) ?? null, depart = avant;
      avant = p;
      clearTimeout(minuterie);
      if (!ouvert && !li) return;
      if (ouvert && li !== ouvert && depart && versLeCadre(depart, p, ouvert.querySelector('ul').getBoundingClientRect())) minuterie = setTimeout(ouvrir, 50, li);
      else ouvrir(li);
    });
    document.addEventListener('pointerdown', e => { if (!menu.contains(e.target)) ouvrir(null); });
    menu.addEventListener('focusout', e => { if (e.relatedTarget && !menu.contains(e.relatedTarget)) ouvrir(null); });
    lignes.forEach(li => {
      const bouton = li.firstElementChild;
      bouton.addEventListener('click', e => ouvrir(li === ouvert && e.detail === 0 ? null : li));
      li.addEventListener('keydown', e => {
        const liens = [...li.querySelectorAll('a')], i = liens.indexOf(document.activeElement);
        if (e.key === 'ArrowRight' && i < 0) { ouvrir(li); liens[0].focus(); }
        else if ((e.key === 'ArrowLeft' || e.key === 'Escape') && li === ouvert) { bouton.focus(); ouvrir(null); }
        else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
          const groupe = i < 0 ? lignes.map(l => l.firstElementChild) : liens, rang = groupe.indexOf(document.activeElement);
          groupe[(rang + (e.key === 'ArrowDown' ? 1 : -1) + groupe.length) % groupe.length].focus();
        } else return;
        e.preventDefault();
      });
    });
  });
}
```

```css demo
.stage:has(.fx-sous) { justify-content: start; }
```

```js demo
document.querySelectorAll('.fx-sous a').forEach(a => a.addEventListener('click', e => e.preventDefault()));
```

**Pièges** : au doigt il n'y a pas de survol, le sous-menu s'ouvre au toucher. Sur un téléphone, l'ouvrir dessous plutôt qu'à côté. Le calcul repart de la position précédente, pas de celle de l'ouverture : c'est ce qui permet de changer d'avis tout de suite.
