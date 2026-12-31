# 36. Toucher en haut pour remonter

**Essayer** : fais défiler la liste, puis touche son titre.

**Tags** : défilement, tactile

**Quand** : longue liste ou long article sur téléphone. Le geste existe sur iPhone (toucher l'heure) ; le reprendre sur le titre collé en haut de page aide tout le monde.

**À dire à Claude** : « tap sur la barre du haut pour remonter ».

**Règle** : un seul toucher sur l'en-tête ramène au début, en une demi-seconde au plus, même depuis très loin. Un petit repère montre que c'est possible dès que l'on a quitté le haut.

```html
<div class="fx-haut demo-boite"><button class="fx-haut__titre" type="button"><b>Messages</b><span aria-hidden="true">↑</span></button><div></div></div>
```

```css
.fx-haut { overflow-y: auto; }
.fx-haut__titre { position: sticky; top: 0; z-index: 1; }
.fx-haut__titre span { opacity: 0; transition: opacity .15s; }
.fx-haut.est-descendu .fx-haut__titre span { opacity: 1; }
```

```js
function remonter(cadre) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { cadre.scrollTop = 0; return; }
  cadre.scrollTop = Math.min(cadre.scrollTop, cadre.clientHeight * 3); // de très loin : on saute, puis on glisse
  cadre.scrollTo({ top: 0, behavior: 'smooth' });
}
function initHaut(root = document) {
  root.querySelectorAll('.fx-haut').forEach(cadre => {
    const titre = cadre.querySelector('.fx-haut__titre');
    const voir = () => { const bas = cadre.scrollTop > 40; cadre.classList.toggle('est-descendu', bas); bas ? titre.setAttribute('aria-label', 'Messages, remonter en haut') : titre.removeAttribute('aria-label'); };
    cadre.addEventListener('scroll', voir, { passive: true });
    titre.addEventListener('click', () => remonter(cadre));
  });
}
```

```css demo
.fx-haut { width: min(290px, 100%); height: 236px; padding: 0; } .fx-haut__titre { display: flex; justify-content: space-between; align-items: center; width: 100%; min-height: 50px; padding: 0 16px; border: 0; border-bottom: 1px solid #dde1e7; background: #fff; color: #16181d; font: inherit; font-size: 18px; text-align: left; cursor: pointer; } .fx-haut p { margin: 0; padding: 12px 16px; border-bottom: 1px solid #eef0f3; }
```

```js demo
(() => {
  const cadre = document.querySelector('.fx-haut');
  cadre.lastElementChild.append(...Array.from({ length: 60 }, (_, i) => Object.assign(document.createElement('p'), { textContent: i ? `Message ${i + 1}` : 'Début de la liste' })));
  cadre.scrollTop = 700;
})();
```

**Pièges** : ne pas mettre ce geste sur un titre qui ouvre déjà autre chose. Dans Safari, toucher l'heure ne remonte que la page elle-même : si la liste défile dans son propre cadre, le geste du téléphone ne marche plus, d'où l'intérêt de laisser défiler la page entière.
