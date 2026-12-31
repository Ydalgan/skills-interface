# 82. Vague de dominos

**Essayer** : regarde la vague faire le tour.

**Tags** : chargement

**Quand** : attente ordinaire, partout où l'on mettrait un rond qui tourne.

**À dire à Claude** : « domino wave », un cercle de dominos qui tombent l'un après l'autre.

**Mouvement mesuré** : dix-huit lamelles se couchent de 55° et passent à l'orange l'une après l'autre, puis se relèvent. Un tour en 1,6 s.

```html
<div class="ch" role="status" aria-label="Chargement"><div class="ch-dominos" aria-hidden="true"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i><i style="--i:7"></i><i style="--i:8"></i><i style="--i:9"></i><i style="--i:10"></i><i style="--i:11"></i><i style="--i:12"></i><i style="--i:13"></i><i style="--i:14"></i><i style="--i:15"></i><i style="--i:16"></i><i style="--i:17"></i></div><p>Chargement</p></div>
```

```css
.ch-dominos { position: relative; width: 1em; height: 1em; margin: 0 auto 10px; font-size: 150px; }
.ch-dominos i { position: absolute; left: 47%; top: 0; width: 6%; height: 17%; transform-origin: 50% .5em; rotate: calc(var(--i) * 20deg); } .ch-dominos i::before { content: ""; position: absolute; inset: 0; border-radius: 99px; background: #c9c3ba; transform-origin: 50% 100%; animation: ch-domino 1.6s linear infinite; animation-delay: calc(var(--i) / 18 * 1.6s - 1.6s); }
@keyframes ch-domino { 0%, 100% { rotate: 0deg; background: #c9c3ba; } 8%, 26% { rotate: 55deg; background: #ff7a14; } 42% { rotate: 0deg; background: #c9c3ba; } }
@media (prefers-reduced-motion: reduce) { .ch-dominos i::before { animation: none; } }
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : change de taille avec `font-size` : lisible à partir de 28 px environ. En dessous, passer à neuf lamelles.
