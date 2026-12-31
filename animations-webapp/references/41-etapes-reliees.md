# 41. Étapes reliées

**Essayer** : appuie sur « Suivant », puis « Retour ».

**Tags** : navigation, formulaire

**Quand** : création en plusieurs étapes, commande, inscription, suivi d'un dossier ou d'une livraison.

**À dire à Claude** : « progress indicators, relie chaque étape finie à la suivante ».

**Mouvement mesuré** : la coche apparaît, le trait se remplit vers l'étape suivante en 220 ms, puis seulement le rond suivant s'allume. Sans le trait, les ronds changent d'état sans lien entre eux.

```html
<div class="fx-fil">
  <p role="status">Étape 1 sur 3</p>
  <ol><li><i>1</i><b>Détails</b><small>Nom et dates</small></li><li><i>2</i><b>Équipe</b><small>Inviter des personnes</small></li><li><i>3</i><b>Vérification</b><small>Tout relire</small></li></ol>
  <div><button class="fx-focus" type="button" data-pas="-1">Retour</button><button class="fx-focus" type="button" data-pas="1">Suivant</button></div>
</div>
```

```css
.fx-fil ol { margin: 0; padding: 0; list-style: none; }
.fx-fil li { position: relative; display: grid; padding: 2px 0 14px 42px; color: #9aa0ab; transition: color .15s; }
.fx-fil li:not(:last-child)::after { content: ""; position: absolute; left: 13px; top: 28px; bottom: 0; width: 2px; background: linear-gradient(#fff, #fff) no-repeat 0 0 / 100% 0 #41444d; transition: background-size .22s ease-out; }
.fx-fil i { position: absolute; left: 0; top: 0; display: grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; box-shadow: inset 0 0 0 1.5px #6b707b; font-style: normal; font-size: 14px; font-weight: 700; transition: background .15s, color .15s; }
.fx-fil li.est-faite::after { background-size: 100% 100%; }
.fx-fil li:is(.est-faite, [aria-current]) { color: #fff; }
.fx-fil li:is(.est-faite, [aria-current]) i { background: #fff; color: #15161a; }
.fx-fil li[aria-current], .fx-fil li[aria-current] i { transition-delay: .2s; } /* le trait arrive, puis le rond s'allume */
@media (prefers-reduced-motion: reduce) { .fx-fil li, .fx-fil li i, .fx-fil li::after { transition: none !important; } }
```

```js
function allerEtape(fil, rang) {
  const etapes = [...fil.querySelectorAll('li')];
  etapes.forEach((li, i) => {
    li.classList.toggle('est-faite', i < rang);
    li.querySelector('i').textContent = i < rang ? '✓' : i + 1;
    i === rang ? li.setAttribute('aria-current', 'step') : li.removeAttribute('aria-current');
  });
  fil.querySelector('[role=status]').textContent = rang < etapes.length ? `Étape ${rang + 1} sur ${etapes.length}` : 'Projet créé';
}
```

```css demo
.fx-fil { width: min(290px, 100%); padding: 14px 18px 16px; border-radius: 18px; background: #15161a; color: #fff; font-size: 15px; line-height: 1.3; } .fx-fil p { margin: 0 0 10px; color: #b4b9c4; font-size: 14px; } .fx-fil small { font-size: 13px; }
.fx-fil > div { display: grid; grid-template-columns: 1fr 1.6fr; gap: 8px; } .fx-fil button { min-height: 44px; border: 0; border-radius: 10px; background: #fff; color: #15161a; font: inherit; font-weight: 600; cursor: pointer; } .fx-fil button:first-child { background: #30333b; color: #fff; }
```

```js demo
(() => {
  const fil = document.querySelector('.fx-fil'); let rang = 0;
  allerEtape(fil, rang);
  fil.querySelectorAll('button').forEach(b => b.addEventListener('click', () => { rang = rang === 3 ? 0 : fxClamp(rang + Number(b.dataset.pas), 0, 3); allerEtape(fil, rang); }));
})();
```

**Pièges** : pas plus de cinq étapes, et un nom pour chacune. Une étape finie doit rester ouvrable pour corriger. Avancer seulement quand l'étape est vraiment valide, sinon le trait ment.
