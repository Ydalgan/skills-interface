# 110. Molette horaire

**Essayer** : fais rouler les heures et les minutes.

**Tags** : formulaire, tactile

**Quand** : heure d'un rendez-vous, durée, rappel, sur téléphone surtout.

**À dire à Claude** : « time picker », la molette roule et s'arrête d'un clic sur la bonne heure.

**Mouvement mesuré** : le défilement garde son élan et se cale sur une valeur. Les nombres pâlissent et rapetissent en s'éloignant du milieu.

```html
<div class="mi-heure" role="group" aria-label="Heure du rendez-vous"><div class="mi-heure__roue" tabindex="0" role="spinbutton" aria-label="Heures" data-max="23" data-pas="1" data-valeur="17"></div><b aria-hidden="true">:</b><div class="mi-heure__roue" tabindex="0" role="spinbutton" aria-label="Minutes" data-max="55" data-pas="5" data-valeur="0"></div></div>
```

```css
.mi-heure { position: relative; display: flex; align-items: center; justify-content: center; gap: 8px; width: 220px; height: 220px; border-radius: 26px; background: linear-gradient(#d3f4f8, #d3f4f8) center / calc(100% - 24px) 44px no-repeat, #fff; color: #06323a; font-size: 26px; font-weight: 700; font-variant-numeric: tabular-nums; }
.mi-heure__roue { width: 72px; height: 220px; padding: 88px 0; overflow-y: auto; scroll-snap-type: y mandatory; scrollbar-width: none; overscroll-behavior: contain; outline: none; text-align: center; border-radius: 14px; } .mi-heure__roue::-webkit-scrollbar { display: none; } .mi-heure__roue:focus-visible { box-shadow: 0 0 0 3px #0b7285; }
.mi-heure__roue span { display: block; height: 44px; line-height: 44px; scroll-snap-align: center; }
```

```js
function initHeure(root = document) {
  root.querySelectorAll('.mi-heure__roue').forEach(roue => {
    const { max, pas, valeur } = roue.dataset, n = max / pas + 1, H = 44;
    roue.innerHTML = Array.from({ length: n }, (_, i) => `<span>${String(i * pas).padStart(2, '0')}</span>`).join('');
    roue.setAttribute('aria-valuemin', 0); roue.setAttribute('aria-valuemax', max);
    let vu = -1;
    const suivre = () => {
      const p = roue.scrollTop / H, i = Math.round(p);
      for (let k = Math.max(0, i - 3); k <= Math.min(n - 1, i + 3); k++) { const e = Math.min(3, Math.abs(k - p)); roue.children[k].style.cssText = `opacity:${1 - e * .32};scale:${1 - e * .1}`; }
      if (i === vu) return;
      vu = i; roue.setAttribute('aria-valuenow', i * pas); navigator.vibrate?.(4);
      roue.dispatchEvent(new CustomEvent('fx:change', { bubbles: true, detail: { valeur: i * pas } }));
    };
    const aller = i => roue.scrollTo({ top: fxClamp(i, 0, n - 1) * H, behavior: fxReduced() ? 'auto' : 'smooth' });
    roue.addEventListener('scroll', suivre, { passive: true });
    roue.addEventListener('keydown', e => { const d = { ArrowDown: 1, ArrowUp: -1 }[e.key]; if (d) { e.preventDefault(); aller(vu + d); } });
    roue.addEventListener('click', e => { const i = [...roue.children].indexOf(e.target); if (i >= 0) aller(i); });
    roue.scrollTop = valeur / pas * H; suivre();
  });
}
```

```css demo
.stage { background: #abe9f0; }
```

**Pièges** : sur ordinateur, proposer aussi un champ où taper l'heure. La petite vibration n'existe pas sur iPhone, ne pas compter dessus.
