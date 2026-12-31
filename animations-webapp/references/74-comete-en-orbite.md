# 74. Comète en orbite

**Essayer** : regarde la comète passer d'une orbite à l'autre.

**Tags** : chargement

**Quand** : analyse, calcul, assistant qui réfléchit : attente de deux secondes ou plus.

**À dire à Claude** : « orbit trace », une comète suit trois orbites croisées.

**Mouvement mesuré** : la traînée parcourt une courbe d'un seul tenant dessinant trois ellipses, à vitesse constante, plus épaisse vers la tête.

```html
<div class="ch" role="status" aria-label="Analyse en cours"><svg class="ch-orbite" viewBox="-100 -90 200 180" aria-hidden="true"><path class="fond"/><path class="queue" pathLength="100"/><path class="queue b" pathLength="100"/><circle r="5"/></svg><p>Analyse en cours</p></div>
```

```css
.ch-orbite { width: 220px; } .ch-orbite path { fill: none; stroke: #ff7a14; stroke-linecap: round; } .ch-orbite .fond { stroke: #0002; stroke-width: 1; }
.ch-orbite .queue { stroke-width: 1.5; stroke-dasharray: 26 74; } .ch-orbite .queue.b { stroke-width: 4; stroke-dasharray: 11 89; } .ch-orbite circle { fill: #ff7a14; }
```

```js
function initOrbite(root = document) {
  root.querySelectorAll('.ch-orbite').forEach(svg => {
    const n = 260, points = Array.from({ length: n }, (_, i) => { const a = i / n * 5 * Math.PI, f = a / 5 + .35; // une ellipse qui pivote d'un demi-tour en deux tours et demi
      return `${(88 * Math.cos(a) * Math.cos(f) - 34 * Math.sin(a) * Math.sin(f)).toFixed(1)} ${(80 * Math.cos(a) * Math.sin(f) + 34 * Math.sin(a) * Math.cos(f)).toFixed(1)}`; });
    const [fond, longue, courte] = svg.querySelectorAll('path'), tete = svg.querySelector('circle');
    [fond, longue, courte].forEach(p => p.setAttribute('d', `M${points.join('L')}z`));
    const total = fond.getTotalLength();
    let k = .3;
    const poser = () => {
      const p = fond.getPointAtLength(k * total);
      tete.setAttribute('cx', p.x); tete.setAttribute('cy', p.y);
      longue.style.strokeDashoffset = 26 - k * 100; courte.style.strokeDashoffset = 11 - k * 100;
    };
    poser();
    if (!fxReduced()) fxLoop(svg, dt => { k = (k + dt / 3.2) % 1; poser(); });
  });
}
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : purement décoratif, il ne dit rien de l'avancement. Au-delà de dix secondes, ajouter ce qui se passe : « Lecture du document 3 sur 8 ».
