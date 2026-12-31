# 47. Retour par le bord

**Essayer** : ouvre les réglages, puis glisse depuis le bord gauche de l'écran.

**Tags** : navigation, tactile

**Quand** : application installée sur téléphone, avec des écrans qui s'empilent : liste puis détail, réglages puis sous-réglage.

**À dire à Claude** : « retour en glissant depuis le bord gauche, comme sur iPhone » (en anglais, *edge swipe back*).

**Mouvement** : l'écran suit le doigt, celui d'avant revient de la gauche plus lentement, avec une ombre entre les deux. Passé un tiers, ou d'un geste vif, le retour se termine ; sinon l'écran reprend sa place.

```html
<div class="fx-ecrans">
  <section><h4>Accueil</h4><p>Bonjour Léa</p><button class="fx-focus" type="button" data-ouvrir>Réglages ›</button></section>
  <section class="fx-ecrans__dessus" inert><button class="fx-focus" type="button" data-retour>‹ Accueil</button><h4>Réglages</h4><p>Langue<br>Notifications<br>Confidentialité</p></section>
</div>
```

```css
.fx-ecrans { --p: 0; position: relative; overflow: hidden; } /* --p : 0 fermé, 1 ouvert */
.fx-ecrans > section { position: absolute; inset: 0; transition: translate .3s var(--fx-out), filter .3s; }
.fx-ecrans > section:first-child { translate: calc(var(--p) * -25%) 0; filter: brightness(calc(1 - var(--p) * .18)); }
.fx-ecrans > .fx-ecrans__dessus { translate: calc((1 - var(--p)) * 115%) 0; box-shadow: -8px 0 24px rgb(0 0 0 / .3); touch-action: pan-y; }
.fx-ecrans.est-tire > section { transition: none; }
@media (prefers-reduced-motion: reduce) { .fx-ecrans > section { transition: none; } }
```

```js
function initEcrans(root = document) {
  root.querySelectorAll('.fx-ecrans').forEach(el => {
    const [dessous, dessus] = el.children, ouvrir = el.querySelector('[data-ouvrir]'), retour = el.querySelector('[data-retour]');
    let depart = null, dernier = null, vitesse = 0;
    const aller = (ouvert, focus = false) => { el.style.setProperty('--p', ouvert ? 1 : 0); dessus.inert = !ouvert; dessous.inert = ouvert; if (focus) (ouvert ? retour : ouvrir).focus({ preventScroll: true }); };
    ouvrir.addEventListener('click', () => aller(true, true));
    retour.addEventListener('click', () => aller(false, true));
    dessus.addEventListener('pointerdown', e => { if (e.button === 0 && e.clientX - el.getBoundingClientRect().left < 32) depart = dernier = { x: e.clientX, t: e.timeStamp }; }); // seulement depuis le bord
    dessus.addEventListener('pointermove', e => {
      if (!depart) return;
      const dx = Math.max(0, e.clientX - depart.x);
      if (!el.classList.contains('est-tire')) { if (dx < 6) return; el.classList.add('est-tire'); dessus.setPointerCapture(e.pointerId); }
      vitesse = (e.clientX - dernier.x) / Math.max(1, e.timeStamp - dernier.t); dernier = { x: e.clientX, t: e.timeStamp };
      el.style.setProperty('--p', 1 - fxClamp(dx / el.clientWidth));
    });
    const lacher = e => {
      if (!depart) return;
      depart = null;
      if (!el.classList.contains('est-tire')) return;
      el.classList.remove('est-tire');
      aller(e.type === 'pointercancel' || (Number(el.style.getPropertyValue('--p')) > .67 && vitesse < .5));
    };
    dessus.addEventListener('pointerup', lacher); dessus.addEventListener('pointercancel', lacher);
  });
}
```

```css demo
.fx-ecrans { width: 220px; height: 250px; border: 6px solid #15161a; border-radius: 30px; color: #15161a; background: #fff; user-select: none; -webkit-user-select: none; } .fx-ecrans > section { padding: 16px 18px; background: #fff; } .fx-ecrans > .fx-ecrans__dessus { background: #eef1f6; }
.fx-ecrans h4 { margin: 0 0 6px; font-size: 22px; } .fx-ecrans p { margin: 0 0 16px; line-height: 1.9; } .fx-ecrans button { min-height: 44px; padding: 0 14px; border: 0; border-radius: 10px; background: #2458d6; color: #fff; font: inherit; font-weight: 600; cursor: pointer; } .fx-ecrans [data-retour] { margin-left: -14px; background: none; color: #1f4fc4; }
```

**Pièges** : dans Safari et sur Android, ce geste existe déjà et appartient au navigateur : ne l'ajouter que dans une application installée, sans barre d'adresse, et le vérifier sur l'appareil. Le bouton « ‹ Accueil » reste toujours là. Prévenir avant de quitter un formulaire non enregistré, ou l'enregistrer tout seul (REGLE-16).
