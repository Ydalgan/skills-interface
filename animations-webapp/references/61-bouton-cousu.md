# 61. Bouton cousu

**Essayer** : touche le bouton.

**Tags** : interrupteur, ludique

**Quand** : boutique d'artisan, couture, déco, site au ton chaleureux.

**À dire à Claude** : « sewn on toggle », le bouton avance en cousant sa piste.

**Mouvement mesuré** : le bouton roule vers la droite en 0,9 s et laisse un point serré derrière lui ; à l'arrivée, deux fils se croisent dans ses trous. Au retour, tout se découd plus vite.

```html
<button class="it it-cousu" type="button" role="switch" aria-checked="false" aria-label="Emballage cadeau"><svg viewBox="0 0 160 74" aria-hidden="true"><defs><clipPath id="it-c-p"><rect x="5" y="5" width="150" height="64" rx="32"/></clipPath><clipPath id="it-c-f"><rect class="it-cousu__avance" width="160" height="74"/></clipPath></defs><rect width="160" height="74" rx="37" fill="#ece3d0"/><rect x="4" y="4" width="152" height="66" rx="33" fill="none" stroke="#b9a98a" stroke-width="2" stroke-dasharray="6 4"/><g clip-path="url(#it-c-p)"><g clip-path="url(#it-c-f)"><path d="M0 0h160v74H0z" fill="#0f8a58"/><path d="M6 8L9 66L13 8L17 66L21 8L25 66L29 8L33 66L37 8L41 66L45 8L49 66L53 8L57 66L61 8L65 66L69 8L73 66L77 8L81 66L85 8L89 66L93 8L97 66L101 8L105 66L109 8L113 66L117 8L121 66L125 8L129 66L133 8L137 66L141 8L145 66L149 8L153 66" fill="none" stroke="#35c98c" stroke-width="2.5"/></g></g><g class="it__bouton"><g class="it-cousu__roue"><circle cx="37" cy="37" r="30" fill="#fbf5e8"/><circle cx="37" cy="37" r="22" fill="none" stroke="#ded3ba" stroke-width="3"/><g fill="#54492f"><circle cx="30" cy="30" r="3.5"/><circle cx="44" cy="30" r="3.5"/><circle cx="30" cy="44" r="3.5"/><circle cx="44" cy="44" r="3.5"/></g><path class="it-cousu__croix" pathLength="1" d="M30 30l14 14M44 30L30 44" stroke="#0f8a58" stroke-width="4" stroke-linecap="round"/></g></g></svg></button>
```

```css
.it-cousu .it__bouton { transition: translate .5s ease-in-out; } .it-cousu[aria-checked=true] .it__bouton { transition: translate .9s ease-in-out; }
.it-cousu__roue { transform-origin: 37px 37px; transition: rotate .5s ease-in-out; } .it-cousu[aria-checked=true] .it-cousu__roue { rotate: 180deg; transition: rotate .9s ease-in-out; }
.it-cousu__avance { scale: 0 1; transition: scale .5s ease-in-out; } .it-cousu[aria-checked=true] .it-cousu__avance { scale: .8 1; transition: scale .9s ease-in-out; }
.it-cousu__croix { opacity: 0; } .it-cousu[aria-checked=true] .it-cousu__croix { opacity: 1; transition: opacity .15s .9s; }
```

```css demo
.stage { background: #d8c6f5; }
```

**Pièges** : la couture vert foncé porte l'état ; garder au moins cette différence de clarté si les couleurs changent.
