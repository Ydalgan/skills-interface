# 14. Bord élastique

**Essayer** : attrape la liste et tire-la au-delà du bord.

**Tags** : défilement, tactile, liste

**Quand** : panneau, liste ou carte que l'on fait glisser à la souris ou au doigt. L'élastique dit « tu es au bout » sans donner l'impression d'un blocage. Pour une page normale, le téléphone le fait déjà : ne rien ajouter.

**Mouvement mesuré** : sous le doigt, la liste suit de moins en moins à mesure qu'on tire. Au relâchement, elle revient en 0,3 s environ.

**À dire à Claude** : « elastic overscroll », ou « rebond de liste » comme sur iPhone : un peu de résistance en bout de liste, puis retour.

```html
<div class="fx-rubber fx-focus" tabindex="0" role="region" aria-label="Rendez-vous de la semaine">
  <ul><li>Lundi, visite rue Pasteur</li><li>Mardi, état des lieux</li><li>Mercredi, signature</li><li>Jeudi, relevé de compteurs</li><li>Vendredi, remise des clés</li><li>Samedi, portes ouvertes</li></ul>
</div>
```

```css
.fx-rubber { width: min(260px, 100%); height: 230px; overflow-y: auto; overscroll-behavior: contain; border: 4px solid #16181d; border-radius: 26px; background: #dfe2e8; color: #16181d; cursor: grab; touch-action: none; user-select: none; -webkit-user-select: none; scrollbar-width: none; }
.fx-rubber.is-dragging { cursor: grabbing; }
.fx-rubber ul { display: grid; gap: 8px; margin: 0; padding: 10px; list-style: none; }
.fx-rubber li { padding: 13px 14px; border-radius: 12px; background: #fff; font-size: 14px; }
```

```js
function initRubber(root = document) {
  // Résistance croissante : jamais plus que la hauteur visible, quelle que soit la distance tirée.
  const elastique = (d, h) => Math.sign(d) * h * (1 - 1 / (Math.abs(d) * .55 / h + 1));
  root.querySelectorAll('.fx-rubber').forEach(zone => {
    const contenu = zone.firstElementChild;
    let depart = null, retour;
    zone.addEventListener('pointerdown', e => {
      if (e.button) return;
      const dejaTire = new DOMMatrix(getComputedStyle(contenu).transform).m42;
      retour?.cancel();
      contenu.style.transform = `translateY(${dejaTire}px)`;
      zone.setPointerCapture(e.pointerId);
      depart = { y: e.clientY, haut: zone.scrollTop };
      zone.classList.add('is-dragging');
    });
    zone.addEventListener('pointermove', e => {
      if (!depart) return;
      const voulu = depart.haut - (e.clientY - depart.y), max = zone.scrollHeight - zone.clientHeight;
      const borne = fxClamp(voulu, 0, depart.max ??= max);
      zone.scrollTop = borne;
      contenu.style.transform = `translateY(${elastique(borne - voulu, zone.clientHeight)}px)`;
    });
    const lacher = () => {
      if (!depart) return;
      depart = null;
      zone.classList.remove('is-dragging');
      retour = contenu.animate([{ transform: contenu.style.transform || 'none' }, { transform: 'none' }], { duration: fxMs(420), easing: 'cubic-bezier(.22, 1, .36, 1)' });
      contenu.style.transform = '';
    };
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(t => zone.addEventListener(t, lacher));
  });
}
```

**Pièges** : la molette et le clavier gardent le défilement normal, sans élastique. Au doigt, cette version n'a pas d'élan après le relâchement : la réserver aux petites zones.
