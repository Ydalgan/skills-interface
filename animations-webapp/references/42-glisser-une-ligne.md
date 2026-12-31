# 42. Glisser une ligne

**Essayer** : glisse une ligne vers la gauche, un peu puis beaucoup.

**Tags** : liste, tactile

**Quand** : liste de messages, de tâches ou de notifications sur téléphone, avec une action fréquente : archiver, supprimer, marquer comme lu.

**À dire à Claude** : « swipe actions, l'action apparaît sous le doigt pendant le glissement ».

**Mouvement mesuré** : l'action se découvre au rythme du doigt, au lieu d'apparaître d'un coup. Relâchée à mi-chemin, la ligne s'arrête ouverte ; plus loin, elle part et les suivantes remontent en 200 ms.

```html
<ul class="fx-lignes">
  <li><button type="button">Archiver</button><div><i style="background:#8b3ff0"></i><b>Réunion de lundi</b><small>Équipe, 9:41</small></div></li>
  <li><button type="button">Archiver</button><div><i style="background:#2f6fed"></i><b>Maquette à relire</b><small>Design, 10:02</small></div></li>
  <li><button type="button">Archiver</button><div><i style="background:#ef8b2c"></i><b>Facture payée</b><small>Compta, 11:30</small></div></li>
</ul>
```

```css
.fx-lignes li { position: relative; overflow: hidden; }
.fx-lignes li > div { position: relative; background: #15161a; touch-action: pan-y; cursor: grab; transition: translate .25s var(--fx-out); user-select: none; -webkit-user-select: none; }
.fx-lignes li > button { position: absolute; inset: 0 0 0 auto; width: max(96px, var(--fx-tire, 0px)); border: 0; background: #2458d6; color: #fff; font: inherit; font-size: 14px; font-weight: 600; cursor: pointer; }
.fx-lignes li > button:focus-visible { outline: 3px solid #fff; outline-offset: -5px; }
.fx-lignes li.est-tiree > div { transition: none; cursor: grabbing; }
```

```js
function initLignes(root = document) {
  root.querySelectorAll('.fx-lignes li').forEach(li => {
    const ligne = li.querySelector('div'), action = li.querySelector('button'), OUVERT = 96;
    let depart = null, base = 0, x = 0;
    const poser = v => { x = v; ligne.style.translate = `${v}px 0`; li.style.setProperty('--fx-tire', `${-v}px`); };
    const partir = async () => {
      li.classList.remove('est-tiree'); poser(-li.clientWidth); action.disabled = true;
      await li.animate([{ height: `${li.offsetHeight}px` }, { height: `${li.offsetHeight}px`, offset: .45 }, { height: 0 }], { duration: fxMs(360), easing: 'ease-in-out' }).finished;
      li.hidden = true; fxAction(li);
    };
    ligne.addEventListener('pointerdown', e => { if (e.button === 0) { depart = { x: e.clientX, id: e.pointerId }; base = x; } });
    ligne.addEventListener('pointermove', e => {
      if (!depart) return;
      const dx = e.clientX - depart.x;
      if (!li.classList.contains('est-tiree')) { if (Math.abs(dx) < 6) return; li.classList.add('est-tiree'); ligne.setPointerCapture(depart.id); }
      poser(Math.min(0, base + dx));
    });
    const lacher = e => {
      if (!depart) return;
      depart = null;
      if (!li.classList.contains('est-tiree')) { if (e.type === 'pointerup') poser(0); return; }
      li.classList.remove('est-tiree');
      if (e.type === 'pointerup' && x < -li.clientWidth * .55) partir(); else poser(x < -OUVERT / 2 ? -OUVERT : 0);
    };
    ligne.addEventListener('pointerup', lacher); ligne.addEventListener('pointercancel', lacher);
    action.addEventListener('click', partir);
    action.addEventListener('focus', () => { if (action.matches(':focus-visible')) poser(-OUVERT); });
    action.addEventListener('blur', () => { if (!action.disabled) poser(0); });
  });
}
```

```css demo
.fx-lignes { width: min(320px, 100%); height: 192px; margin: 0; padding: 0; border-radius: 16px; background: #15161a; color: #fff; list-style: none; overflow: hidden; }
.fx-lignes li + li { border-top: 1px solid #30333b; } .fx-lignes li > div { display: grid; grid-template-columns: 44px 1fr; align-content: center; height: 63px; padding: 0 14px; line-height: 1.3; }
.fx-lignes i { grid-row: 1 / 3; align-self: center; width: 28px; height: 28px; border-radius: 50%; } .fx-lignes small { color: #b4b9c4; font-size: 14px; }
```

```js demo
document.querySelectorAll('.fx-lignes li').forEach(li => li.addEventListener('fx:action', () => setTimeout(() => {
  li.hidden = false; li.style.removeProperty('--fx-tire'); li.querySelector('div').style.translate = ''; li.querySelector('button').disabled = false;
}, 1600)));
```

**Pièges** : le geste est invisible : garder la même action dans le détail ou un menu. Archiver s'annule avec REGLE-15 ; pour une suppression définitive, s'arrêter à la ligne ouverte. Ne pas glisser depuis le bord gauche de l'écran, réservé au retour (ANIM-47). Pour valider un engagement, voir ANIM-18.
