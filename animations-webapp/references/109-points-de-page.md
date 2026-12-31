# 109. Points de page

**Essayer** : touche « Suivant », ou fais glisser l'écran.

**Tags** : navigation, haut de page, tactile

**Quand** : premiers écrans d'une appli, visite guidée, petit carrousel.

**À dire à Claude** : « page dots », un seul rond se transforme d'un écran à l'autre.

**Mouvement mesuré** : le disque reste en place, l'image tourne et change dedans, le texte glisse. Le point actif s'étire en trait en 0,3 s.

```html
<section class="mi-ecrans" aria-roledescription="carrousel" aria-label="Présentation"><div class="mi-ecrans__rond" aria-hidden="true"></div><div class="mi-ecrans__texte" aria-live="polite"><h3></h3><p></p></div><div class="mi-ecrans__bas"><span aria-hidden="true"></span><button type="button">Suivant</button></div></section>
```

```css
.mi-ecrans { display: grid; justify-items: center; gap: 8px; width: min(248px, 100%); padding: 16px; border-radius: 24px; background: #fff; color: #241a3d; text-align: center; touch-action: pan-y; }
.mi-ecrans__rond { position: relative; width: 104px; height: 104px; border-radius: 50%; background: #efe6ff; overflow: hidden; } .mi-ecrans__rond svg { position: absolute; inset: 14px; opacity: 0; scale: .4; rotate: 60deg; transition: opacity .2s, scale .4s var(--fx-out), rotate .4s var(--fx-out); } .mi-ecrans__rond svg.is-avant { rotate: -60deg; } .mi-ecrans__rond svg.is-la { opacity: 1; scale: 1; rotate: 0deg; }
.mi-ecrans h3 { margin: 0; font-size: 18px; } .mi-ecrans p { margin: 2px 0 0; color: #5b5370; font-size: 14px; }
.mi-ecrans__bas { display: flex; align-items: center; justify-content: space-between; width: 100%; } .mi-ecrans__bas span { display: flex; gap: 6px; } .mi-ecrans__bas i { width: 8px; height: 8px; border-radius: 9px; background: #cbb8ee; transition: width .3s var(--fx-out), background .3s; } .mi-ecrans__bas i.is-la { width: 24px; background: #6d35c9; }
.mi-ecrans button { min-height: 44px; padding: 0 18px; border: 0; border-radius: 99px; background: #6d35c9; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
@media (prefers-reduced-motion: reduce) { .mi-ecrans * { transition: none !important; } }
```

```js
function initEcrans(root = document) {
  const ecrans = [ // image, titre, phrase
    ['<circle cx="33" cy="33" r="20" fill="#fff" stroke="#6d35c9" stroke-width="8"/><path d="M48 48l17 17" stroke="#241a3d" stroke-width="9" stroke-linecap="round"/>', 'Trouve un lieu', 'Un endroit qui vaut le détour'],
    ['<circle cx="38" cy="38" r="31" fill="#6d35c9"/><path d="M38 20v18l12 8" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>', 'Choisis une heure', 'Quand cela t’arrange'],
    ['<path d="M38 5c17 0 27 12 27 26 0 15-15 24-20 31H31C26 55 11 46 11 31 11 17 21 5 38 5z" fill="#6d35c9"/><path d="M38 5c8 8 10 40 3 57h-6C28 45 30 13 38 5z" fill="#a77be8"/><rect x="31" y="65" width="14" height="9" rx="3" fill="#241a3d"/>', 'C’est parti', 'On s’occupe du reste'],
  ];
  root.querySelectorAll('.mi-ecrans').forEach(el => {
    const rond = el.querySelector('.mi-ecrans__rond'), texte = el.querySelector('.mi-ecrans__texte'), points = el.querySelector('span'), b = el.querySelector('button');
    rond.innerHTML = ecrans.map(e => `<svg viewBox="0 0 76 76">${e[0]}</svg>`).join(''); points.innerHTML = ecrans.map(() => '<i></i>').join('');
    let k = 0, x0 = null;
    const montrer = (n, sens = 1) => {
      k = (n + ecrans.length) % ecrans.length;
      [...rond.children].forEach((s, i) => { s.classList.toggle('is-la', i === k); s.classList.toggle('is-avant', i < k); });
      [...points.children].forEach((p, i) => p.classList.toggle('is-la', i === k));
      texte.children[0].textContent = ecrans[k][1]; texte.children[1].textContent = ecrans[k][2];
      b.textContent = k === ecrans.length - 1 ? 'Commencer' : 'Suivant';
      texte.animate({ translate: [`${sens * 24}px`, '0px'], opacity: [0, 1] }, { duration: fxMs(280), easing: 'cubic-bezier(.22, 1, .36, 1)' });
    };
    b.addEventListener('click', () => montrer(k + 1));
    el.addEventListener('pointerdown', e => { x0 = e.clientX; });
    el.addEventListener('pointerup', e => { const d = e.clientX - x0; if (x0 !== null && Math.abs(d) > 40 && k - Math.sign(d) >= 0 && k - Math.sign(d) < ecrans.length) montrer(k - Math.sign(d), -Math.sign(d)); x0 = null; });
    el.addEventListener('pointercancel', () => { x0 = null; });
    montrer(0);
  });
}
```

```css demo
.stage { background: #e2d5ff; }
```

**Pièges** : trois écrans, pas plus, et toujours un moyen de passer. Ne pas faire défiler tout seul.
