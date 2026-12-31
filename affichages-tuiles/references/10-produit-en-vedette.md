# 10. Produit en vedette

**Essayer** : change de finition avec les flèches.

**Tags** : image, haut de page

**Quand** : page d'accueil d'un produit, boutique avec peu d'articles, présentation d'un objet ou d'un lieu.

**Reconnaître** : fond uni presque de la couleur du produit, produit immense, titre en capitales fines où un seul mot est gras. Le prix est posé près de l'image, un seul bouton au trait, et une fine barre en bas pour passer d'un modèle à l'autre.

**Origine** : une vidéo de refonte d'un site de vélos. Ce qui a été fait, dans l'ordre : retirer les trois cartes du bas et le dégradé bleu, agrandir le produit, simplifier le titre, alléger le menu et le souligner d'un filet, déplacer le prix, fondre deux boutons en un seul, ajouter la barre de défilement. Objet et code originaux.

```html
<div class="tb tb-produit">
  <header><b>HALO</b><span>Détails</span><span>Panier (0)</span></header>
  <svg class="tb-produit__objet" viewBox="0 0 200 200" role="img" aria-label="Lampe Halo"><defs><linearGradient id="halo-m" x1="0" x2="1"><stop stop-color="var(--clair)"/><stop offset=".55" stop-color="var(--metal)"/><stop offset="1" stop-color="var(--ombre)"/></linearGradient><radialGradient id="halo-l"><stop stop-color="#ffe9c4" stop-opacity=".5"/><stop offset="1" stop-color="#ffe9c4" stop-opacity="0"/></radialGradient></defs>
    <ellipse cx="100" cy="118" rx="96" ry="66" fill="url(#halo-l)"/><path d="M100 0v44" stroke="var(--clair)" stroke-width="2"/><path d="M84 44h32l8 16c30 6 52 28 56 58H20c4-30 26-52 56-58z" fill="url(#halo-m)"/><ellipse cx="100" cy="118" rx="80" ry="13" fill="var(--ombre)"/><ellipse cx="100" cy="119" rx="60" ry="8" fill="#fff1d6"/></svg>
  <section><h2>LA LAMPE <b>HALO</b></h2><p class="tb-produit__finition" role="status"></p><button type="button">Ajouter au panier +</button></section>
  <p class="tb-produit__prix">149 €</p>
  <footer><button type="button" aria-label="Finition précédente">‹</button><i></i><button type="button" aria-label="Finition suivante">›</button></footer>
</div>
```

```css
.tb-produit { --fond: #1b1b1d; --encre: #f3f3f3; --doux: #b9b9bd; --clair: #6b6b70; --metal: #37373b; --ombre: #0e0e10; position: relative; display: grid; grid-template: auto minmax(0, 1fr) auto / minmax(0, 1fr); gap: 0; padding: 0 16px; background: radial-gradient(circle at 76% 45%, color-mix(in srgb, var(--fond) 84%, #fff), var(--fond) 62%); overflow: hidden; }
.tb-produit header { display: flex; align-items: center; gap: 18px; min-height: 42px; border-bottom: 1px solid color-mix(in srgb, var(--encre) 30%, transparent); }
.tb-produit header b { margin-right: auto; letter-spacing: .04em; }
.tb-produit__objet { position: absolute; top: 42px; right: -7%; height: calc(100% - 88px); aspect-ratio: 1; }
.tb-produit section { position: relative; align-self: center; display: grid; justify-items: start; gap: 8px; }
.tb-produit h2 { max-width: 5em; font-size: clamp(32px, 11cqw, 54px); font-weight: 300; line-height: .98; letter-spacing: -.02em; } .tb-produit h2 b { font-weight: 800; }
.tb-produit__finition { color: var(--doux); }
.tb-produit section button { min-height: 44px; padding: 0 16px; border: 1.5px solid var(--encre); background: var(--fond); font-weight: 600; }
.tb-produit__prix { position: absolute; top: 56px; right: 18px; font-weight: 600; } .tb-produit__prix::before { content: "● "; font-size: 10px; vertical-align: 2px; }
.tb-produit footer { position: relative; display: flex; align-items: center; justify-content: center; gap: 12px; min-height: 46px; }
.tb-produit footer button { width: 44px; height: 44px; font-size: 26px; line-height: 1; text-align: center; }
.tb-produit footer i { --part: 33.3%; --rang: 0; width: 120px; height: 2px; background: color-mix(in srgb, var(--encre) 30%, transparent); } .tb-produit footer i::before { content: ""; display: block; width: var(--part); height: 100%; background: var(--encre); translate: calc(100% * var(--rang)); transition: translate .3s cubic-bezier(.22, 1, .36, 1); }
```

```js
function initProduit(root = document) {
  const finitions = [ // une entrée par modèle : ici de simples couleurs, en vrai une image chacune
    ['Noir mat', '#1b1b1d', '#f3f3f3', '#b9b9bd', '#6b6b70', '#37373b', '#0e0e10'],
    ['Terre cuite', '#5e2517', '#fff3ec', '#f0c9ba', '#d77a58', '#a8492b', '#3f170d'],
    ['Craie', '#dcd8cf', '#1c1b18', '#504c43', '#ffffff', '#ece8de', '#a9a393'],
  ];
  root.querySelectorAll('.tb-produit').forEach(p => {
    const [avant, apres] = p.querySelectorAll('footer button'), barre = p.querySelector('footer i');
    let rang = 0;
    const poser = pas => {
      rang = (rang + pas + finitions.length) % finitions.length;
      const [nom, ...couleurs] = finitions[rang];
      ['--fond', '--encre', '--doux', '--clair', '--metal', '--ombre'].forEach((v, i) => p.style.setProperty(v, couleurs[i]));
      p.querySelector('.tb-produit__finition').textContent = nom;
      barre.style.setProperty('--part', 100 / finitions.length + '%'); barre.style.setProperty('--rang', rang);
    };
    avant.addEventListener('click', () => poser(-1)); apres.addEventListener('click', () => poser(1)); poser(0);
  });
}
```

```css demo
.stage:has(.tb-produit) { container-type: inline-size; }
```

**Pièges** : ce style vit de la photo : détourée ou prise sur le même fond, nette en très grand. Sans belle image, prendre un autre affichage. Avis, garanties et caractéristiques ne disparaissent pas, ils descendent plus bas dans la page. Ce style change la disposition : le dire avant de l'appliquer.
