# 68. Piste à billes

**Essayer** : suis la bille.

**Tags** : chargement, ludique

**Quand** : premier chargement d'une page de profil, d'un article ou d'une liste.

**À dire à Claude** : « marble run », le squelette de la page devient une piste à billes.

**Mouvement mesuré** : la photo ronde du squelette roule sur les lignes. Chaque ligne penche à son passage, la bille tombe sur la suivante et repart dans l'autre sens, puis remonte au départ.

```html
<div class="ch ch-billes" role="status" aria-label="Chargement de la page"><i></i><i></i><i></i><i></i><b></b></div>
```

```css
.ch-billes { position: relative; width: 260px; height: 190px; }
.ch-billes i { position: absolute; left: 0; width: 200px; height: 12px; border-radius: 9px; background: #ffffffe0; }
.ch-billes i:nth-child(1) { top: 40px; left: 44px; width: 156px; animation: ch-l1 4s ease-in-out infinite; } .ch-billes i:nth-child(2) { top: 84px; left: 50px; animation: ch-l2 4s ease-in-out infinite; } .ch-billes i:nth-child(3) { top: 128px; width: 210px; animation: ch-l3 4s ease-in-out infinite; } .ch-billes i:nth-child(4) { top: 172px; width: 130px; }
.ch-billes b { position: absolute; top: 0; left: 0; width: 32px; height: 32px; border-radius: 50%; background: radial-gradient(circle at 50% 36%, #7a4b00 0 5px, #0000 6px), radial-gradient(ellipse 11px 8px at 50% 78%, #7a4b00 96%, #0000), #ffc531; animation: ch-bille 4s linear infinite; }
@keyframes ch-l1 { 0%, 6%, 32%, 100% { rotate: 0deg; } 12%, 24% { rotate: 6deg; } }
@keyframes ch-l2 { 0%, 26%, 56%, 100% { rotate: 0deg; } 34%, 48% { rotate: -6deg; } }
@keyframes ch-l3 { 0%, 50%, 82%, 100% { rotate: 0deg; } 58%, 74% { rotate: 6deg; } }
@keyframes ch-bille { 0% { translate: 4px 30px; rotate: 0deg; } 5% { translate: 22px 4px; rotate: 60deg; } 9% { translate: 46px 6px; rotate: 120deg; } 25% { translate: 184px 15px; rotate: 540deg; } 30% { translate: 208px 45px; rotate: 600deg; } 34% { translate: 200px 44px; rotate: 590deg; } 49% { translate: 46px 61px; rotate: 100deg; } 54% { translate: 22px 88px; rotate: 30deg; } 58% { translate: 34px 88px; rotate: 70deg; } 74% { translate: 180px 104px; rotate: 500deg; } 80% { translate: 214px 150px; rotate: 600deg; opacity: 1; } 84% { translate: 224px 170px; opacity: 0; } 85% { translate: 4px 30px; rotate: 0deg; opacity: 0; scale: .4; } 92%, 100% { translate: 4px 30px; rotate: 0deg; opacity: 1; scale: 1; } }
@media (prefers-reduced-motion: reduce) { .ch-billes * { animation: none; } .ch-billes b { translate: 4px 30px; } }
```

```css demo
.stage { background: #8f6bf0; }
```

**Pièges** : attire l'œil bien plus qu'un squelette ordinaire : pas dans un écran ouvert cent fois par jour, où ANIM-05 convient mieux.
