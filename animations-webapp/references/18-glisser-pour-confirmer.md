# 18. Glisser pour confirmer

**Essayer** : fais glisser le rond jusqu'au bout, ou lâche-le avant.

**Tags** : confirmation, tactile, bouton

**Quand** : engagement important sur téléphone : valider un départ, accepter une mission, signer une remise. Sur ordinateur, ANIM-02 est plus naturel. Une seule fois par parcours, sinon le geste devient pénible.

**Mouvement mesuré** : le rond suit le doigt et le texte s'efface sous lui. Arrivé au bout, la piste passe au vert et affiche le résultat. Le retour élastique, si on lâche trop tôt, est un ajout.

```html
<div class="fx-slide" data-done="Mission acceptée">
  <span class="fx-slide__texte">Glisse pour accepter</span>
  <button class="fx-slide__rond fx-focus" type="button" aria-label="Accepter la mission"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button>
</div>
```

```css
.fx-slide { --p: 0; position: relative; display: grid; place-items: center; width: min(300px, 100%); height: 64px; border-radius: 32px; background: #123d2a; color: #fff; font-weight: 600; transition: background .2s; touch-action: none; user-select: none; -webkit-user-select: none; }
.fx-slide__texte { opacity: calc(1 - var(--p) * 1.6); }
.fx-slide__rond { position: absolute; left: 6px; top: 6px; display: grid; place-items: center; width: 52px; height: 52px; padding: 0; border: 0; border-radius: 50%; background: #fff; color: #123d2a; cursor: grab; touch-action: none; }
.fx-slide__rond svg { width: 24px; fill: none; stroke: currentColor; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round; }
.fx-slide.is-done { background: #12833f; }
.fx-slide.is-done .fx-slide__texte { opacity: 1; padding-right: 44px; }
```

```js
function initSlide(root = document) {
  root.querySelectorAll('.fx-slide').forEach(el => {
    const rond = el.querySelector('.fx-slide__rond'), texte = el.querySelector('.fx-slide__texte'), libelle = texte.textContent;
    texte.setAttribute('role', 'status');
    let x = 0, debut = null, fini = false, glisse = false;
    const course = () => el.clientWidth - rond.offsetWidth - 12;
    const placer = (v, doux) => {
      const de = x; x = fxClamp(v, 0, course());
      el.style.setProperty('--p', x / course());
      rond.style.transform = `translateX(${x}px)`;
      if (doux) rond.animate([{ transform: `translateX(${de}px)` }, { transform: `translateX(${x}px)` }], { duration: fxMs(320), easing: 'cubic-bezier(.22, 1, .36, 1)' });
    };
    const valider = () => {
      if (fini) return;
      fini = true; placer(course(), true);
      el.classList.add('is-done'); texte.textContent = el.dataset.done;
      rond.setAttribute('aria-disabled', 'true');
      el.dispatchEvent(new CustomEvent('fx:confirm', { bubbles: true }));
    };
    rond.addEventListener('pointerdown', e => { if (fini || e.button) return; rond.setPointerCapture(e.pointerId); debut = e.clientX - x; glisse = false; });
    rond.addEventListener('pointermove', e => { if (debut === null) return; glisse = true; placer(e.clientX - debut); });
    const lacher = () => { if (debut === null) return; debut = null; x >= course() * .9 ? valider() : placer(0, true); };
    ['pointerup', 'pointercancel'].forEach(t => rond.addEventListener(t, lacher));
    rond.addEventListener('keydown', e => {
      const pas = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!pas || fini) return;
      e.preventDefault(); placer(x + pas * course() / 5, true);
      if (x >= course() * .98) valider();
    });
    // Entrée, lecteur d'écran, commande vocale : pas de glissement possible, donc confirmation classique.
    rond.addEventListener('click', e => { if (!glisse && !fini && e.detail === 0 && confirm(rond.getAttribute('aria-label') + ' ?')) valider(); });
    el.fxReset = () => { fini = false; el.classList.remove('is-done'); texte.textContent = libelle; rond.removeAttribute('aria-disabled'); placer(0, true); };
  });
}
```

```js demo
document.querySelector('.fx-slide').addEventListener('fx:confirm', e => { const el = e.currentTarget; setTimeout(() => el.fxReset(), 1800); });
```

**Pièges** : envoyer la requête dans `fx:confirm` et appeler `fxReset()` si elle échoue, avec un message. Ne pas placer la piste contre le bord gauche de l'écran : sur téléphone, le geste « retour » prendrait le dessus.
