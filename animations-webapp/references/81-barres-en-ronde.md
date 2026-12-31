# 81. Barres en ronde

**Essayer** : regarde les barres se mettre en cercle.

**Tags** : chargement

**Quand** : son, musique, dictée, traitement audio, et toute attente un peu longue.

**À dire à Claude** : « bars to ring », des barres deviennent une ronde de points.

**Mouvement mesuré** : sept barres ondulent, raccourcissent en points et partent en cercle ; la ronde fait un tour, puis tout revient en ligne. 3,4 s.

```html
<div class="ch" role="status" aria-label="Traitement du son"><div class="ch-ronde" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><p>Traitement du son</p></div>
```

```css
.ch-ronde { position: relative; width: 160px; height: 160px; } .ch-ronde i { position: absolute; left: 75px; top: 75px; width: 10px; height: 10px; border-radius: 5px; background: #17171a; } .ch-ronde i:nth-child(4) { background: #ff7a14; }
```

```js
function initRonde(root = document) {
  root.querySelectorAll('.ch-ronde').forEach(el => {
    const barres = [...el.children], lisse = k => k * k * (3 - 2 * k);
    let t = 0;
    const dessiner = () => {
      const k = t % 3.4 / 3.4;
      barres.forEach((b, i) => {
        const retard = Math.abs(i - 3) * .012, u = k - retard;
        const rond = lisse(fxClamp((u - .24) / .14)) * (1 - lisse(fxClamp((u - .78) / .14))); // 0 en ligne, 1 en cercle
        const a = (i - 3) / 7 * 2 * Math.PI + Math.PI / 2 + lisse(fxClamp((k - .3) / .55)) * 2 * Math.PI;
        const x = (i - 3) * 20 * (1 - rond) + Math.cos(a) * 58 * rond, y = Math.sin(a) * 58 * rond;
        const h = 10 + (18 + 14 * Math.sin(t * 7 - i * .9)) * (1 - rond);
        b.style.height = h + 'px'; b.style.translate = `${x}px ${y - h / 2 + 5}px`;
      });
    };
    dessiner();
    if (!fxReduced()) fxLoop(el, dt => { t += dt; dessiner(); });
  });
}
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : pendant une dictée, faire suivre aux barres le vrai volume du micro, et garder la ronde pour l'attente qui suit.
