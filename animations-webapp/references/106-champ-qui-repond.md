# 106. Champ qui répond

**Essayer** : écris un identifiant, puis essaie « admin ».

**Tags** : formulaire, erreur

**Quand** : identifiant, adresse, nom de projet : une saisie que l'on peut vérifier pendant qu'on écrit.

**À dire à Claude** : « text field », le libellé s'écarte, puis une coche et un mot gentil.

**Mouvement mesuré** : le libellé monte en 0,2 s et se colore. Une demi-seconde après la dernière lettre, la coche apparaît avec un petit rebond et le message glisse dessous.

```html
<label class="mi-champ"><span class="mi-champ__nom">Identifiant</span><input type="text" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder=" " maxlength="24"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11"/><path pathLength="1" d="M7 12.5l3.5 3.5 6.5-7.5"/></svg><span class="mi-champ__mot" role="status"></span></label>
```

```css
.mi-champ { position: relative; display: block; width: min(270px, 100%); padding-bottom: 28px; color: #16233f; font-size: 16px; }
.mi-champ input { width: 100%; height: 60px; padding: 20px 48px 0 16px; border: 2px solid #fff; border-radius: 16px; background: #fff; color: inherit; font: inherit; font-weight: 600; outline: none; transition: border-color .2s; } .mi-champ input:focus { border-color: #1f62e0; }
.mi-champ__nom { position: absolute; top: 19px; left: 18px; color: #5b6680; transform-origin: 0 0; pointer-events: none; transition: translate .2s var(--fx-out), scale .2s var(--fx-out), color .2s; } .mi-champ input:is(:focus, :not(:placeholder-shown)) ~ .mi-champ__nom, .mi-champ:has(input:is(:focus, :not(:placeholder-shown))) .mi-champ__nom { translate: 0 -10px; scale: .78; color: #1f62e0; }
.mi-champ svg { position: absolute; top: 18px; right: 14px; width: 24px; fill: #1f62e0; scale: 0; transition: scale .35s var(--fx-spring); } .mi-champ path { fill: none; stroke: #fff; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset .25s .12s; }
.mi-champ[data-etat=libre] svg { scale: 1; } .mi-champ[data-etat=libre] path { stroke-dashoffset: 0; }
.mi-champ__mot { position: absolute; bottom: 0; left: 18px; font-size: 14px; font-weight: 600; opacity: 0; translate: 0 -8px; } .mi-champ[data-etat] .mi-champ__mot { opacity: 1; translate: 0; transition: opacity .2s, translate .25s var(--fx-out); }
.mi-champ[data-etat=pris] input { border-color: #c0262d; } .mi-champ[data-etat=pris] .mi-champ__mot { color: #a81c23; }
@media (prefers-reduced-motion: reduce) { .mi-champ * { transition: none !important; } }
```

```js
// L'application répond avec e.detail.waitUntil(promesse) : true si la saisie convient, sinon la raison en texte.
function initChampRepond(root = document) {
  root.querySelectorAll('.mi-champ').forEach(champ => {
    const saisie = champ.querySelector('input'), mot = champ.querySelector('.mi-champ__mot');
    let id;
    saisie.addEventListener('input', () => {
      clearTimeout(id); delete champ.dataset.etat;
      const valeur = saisie.value.trim();
      if (valeur.length < 3) return;
      id = setTimeout(async () => {
        const rep = await fxAction(champ, { valeur });
        if (saisie.value.trim() !== valeur || rep === undefined) return; // on a continué d'écrire
        mot.textContent = rep === true ? 'Très bon choix, il est libre' : rep;
        champ.dataset.etat = rep === true ? 'libre' : 'pris';
        saisie.setAttribute('aria-invalid', rep !== true);
      }, 500);
    });
  });
}
```

```css demo
.stage { background: #cfe0ff; }
```

```js demo
document.querySelector('.mi-champ').addEventListener('fx:action', e => e.detail.waitUntil(Promise.resolve(e.detail.valeur.toLowerCase() === 'admin' ? 'Déjà pris, essaie admin2' : true)));
```

**Pièges** : ne jamais signaler une erreur pendant que la personne écrit encore. Revérifier au moment d'envoyer : l'identifiant a pu être pris entre-temps.
