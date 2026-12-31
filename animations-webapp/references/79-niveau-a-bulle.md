# 79. Niveau à bulle

**Essayer** : regarde la bulle chercher le milieu.

**Tags** : chargement

**Quand** : étalonnage, vérification, calcul d'un équilibre : comptes, planning, répartition.

**À dire à Claude** : « spirit level », un niveau de maçon qui balance.

**Mouvement mesuré** : la règle penche de 6° d'un côté puis de l'autre en 1,4 s, la bulle remonte vers le côté haut avec un léger retard.

```html
<div class="ch" role="status" aria-label="Vérification en cours"><div class="ch-niveau" aria-hidden="true"><span><i></i></span></div><p>Vérification en cours</p></div>
```

```css
.ch-niveau { display: flex; align-items: center; justify-content: center; width: 230px; height: 62px; margin: 40px 0; border-radius: 20px; background: radial-gradient(circle at 18px 50%, #cfccc5 4px, #0000 5px), radial-gradient(circle at 212px 50%, #cfccc5 4px, #0000 5px), #fff; box-shadow: 0 10px 18px #0002; animation: ch-balance 2.8s ease-in-out infinite; }
.ch-niveau span { position: relative; width: 146px; height: 28px; border-radius: 14px; background: linear-gradient(90deg, #0000 52px, #7a3300 0 54px, #0000 0 92px, #7a3300 0 94px, #0000 0), #ffc291; }
.ch-niveau i { position: absolute; left: 58px; top: 6px; width: 30px; height: 15px; border-radius: 50%; background: #fff6ec; animation: ch-bulle 2.8s ease-in-out .12s infinite; }
@keyframes ch-balance { 0%, 100% { rotate: 6deg; } 50% { rotate: -6deg; } }
@keyframes ch-bulle { 0%, 100% { translate: -48px; } 50% { translate: 48px; } }
@media (prefers-reduced-motion: reduce) { .ch-niveau, .ch-niveau i { animation: none; } }
```

```css demo
.stage { background: #f2f1ee; color: #17171a; }
```

**Pièges** : à la fin, l'arrêter droit, bulle au milieu, avant d'afficher le résultat : c'est la conclusion attendue.
