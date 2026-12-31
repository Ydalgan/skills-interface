# 18. Reprendre où l'on était

**Essayer** : change de salon, commence un message, puis « Quitter et revenir ».

**Tags** : navigation

**Quand** : application que l'on ouvre et ferme sans arrêt. Au retour, retrouver le même écran, le même filtre, la même position et le message commencé, comme dans Slack.

**Règle** : garder trois choses sur l'appareil : l'endroit, la position de défilement, et les brouillons, un par sujet. Mettre l'endroit dans l'adresse de la page quand il doit pouvoir se partager.

```html
<div class="fx-reprise demo-boite">
  <div role="group" aria-label="Salons"><button type="button" data-salon="général"># général</button><button type="button" data-salon="design"># design</button></div>
  <label><span></span><input type="text" placeholder="Écrire un message" autocomplete="off"></label>
  <button class="fx-reprise__quitter fx-focus" type="button">Quitter et revenir</button>
</div>
```

```css
.fx-reprise [aria-pressed=true] { background: #16181d; color: #fff; }
```

```js
// Mémoire de l'appareil. Si le navigateur la refuse, l'application marche quand même.
const memoire = {
  copie: {},
  lire(cle, defaut) { try { return JSON.parse(localStorage.getItem(cle)) ?? defaut; } catch { return this.copie[cle] ?? defaut; } },
  garder(cle, valeur) { this.copie[cle] = valeur; try { localStorage.setItem(cle, JSON.stringify(valeur)); } catch { /* refusée ou pleine */ } },
};
function reprise(el) {
  const boutons = [...el.querySelectorAll('[data-salon]')], champ = el.querySelector('input'), titre = el.querySelector('label span');
  let salon;
  const aller = nom => {
    salon = boutons.some(b => b.dataset.salon === nom) ? nom : boutons[0].dataset.salon; // le salon a pu disparaître
    boutons.forEach(b => b.setAttribute('aria-pressed', b.dataset.salon === salon));
    titre.textContent = `Message dans #${salon}`;
    champ.value = memoire.lire('brouillons', {})[salon] ?? '';
    memoire.garder('salon', salon);
  };
  boutons.forEach(b => b.addEventListener('click', () => aller(b.dataset.salon)));
  champ.addEventListener('input', () => memoire.garder('brouillons', { ...memoire.lire('brouillons', {}), [salon]: champ.value }));
  aller(memoire.lire('salon'));
}
```

```css demo
.fx-reprise { display: grid; gap: 14px; width: min(300px, 100%); transition: opacity .25s; } .fx-reprise.est-parti { opacity: 0; }
.fx-reprise > div { display: flex; gap: 8px; } .fx-reprise label { display: grid; gap: 5px; font-size: 14px; font-weight: 600; }
.fx-reprise button { flex: 1; min-height: 44px; border: 0; border-radius: 10px; background: #e8ebf0; color: #16181d; font: inherit; font-weight: 600; cursor: pointer; }
.fx-reprise input { width: 100%; min-height: 44px; padding: 0 12px; border: 1.5px solid #c9ced6; border-radius: 10px; font: inherit; font-size: 16px; font-weight: 400; }
```

```js demo
(() => {
  const modele = document.querySelector('.fx-reprise').cloneNode(true);
  const poser = el => { reprise(el); el.querySelector('.fx-reprise__quitter').addEventListener('click', () => {
    el.classList.add('est-parti');
    setTimeout(() => { const neuf = modele.cloneNode(true); el.replaceWith(neuf); poser(neuf); }, 900); // tout est recréé, comme à l'ouverture
  }); };
  poser(document.querySelector('.fx-reprise'));
})();
```

**Pièges** : effacer le brouillon une fois le message envoyé, et tout effacer à la déconnexion. Rien de confidentiel dans cette mémoire, surtout sur un appareil partagé. Ne pas ramener quelqu'un devant une page qu'il n'a plus le droit de voir. Pour la position, enregistrer `scrollTop` et la remettre après le chargement du contenu.
