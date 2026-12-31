# 57. Pince de fête foraine

**Essayer** : touche la boule.

**Tags** : interrupteur, ludique

**Quand** : jeu, concours, tirage au sort, page de lancement.

**À dire à Claude** : « claw toggle », une pince attrape le bouton et le dépose de l'autre côté.

**Mouvement mesuré** : la pince descend, se ferme, soulève la boule, traverse et la lâche ; elle rebondit une fois. Un peu moins de 2 s en tout. Les ampoules du cadre s'allument à l'arrivée.

```html
<button class="it it-pince" type="button" role="switch" aria-checked="false" aria-label="Tenter sa chance"><svg viewBox="-6 0 172 172" aria-hidden="true"><path d="M8 10h144" stroke="#2f4668" stroke-width="5" stroke-linecap="round"/><rect y="84" x="-4" width="168" height="82" rx="41" fill="#e2394e"/><rect class="it__piste" y="91" x="3" width="154" height="68" rx="34"/><g class="it-pince__lampes" fill="#fff"><circle cx="37" cy="84" r="2"/><circle cx="53" cy="84" r="2"/><circle cx="70" cy="84" r="2"/><circle cx="86" cy="84" r="2"/><circle cx="103" cy="84" r="2"/><circle cx="119" cy="84" r="2"/><circle cx="135" cy="86" r="2"/><circle cx="149" cy="94" r="2"/><circle cx="159" cy="107" r="2"/><circle cx="163" cy="123" r="2"/><circle cx="161" cy="139" r="2"/><circle cx="152" cy="153" r="2"/><circle cx="139" cy="162" r="2"/><circle cx="123" cy="166" r="2"/><circle cx="107" cy="166" r="2"/><circle cx="90" cy="166" r="2"/><circle cx="74" cy="166" r="2"/><circle cx="57" cy="166" r="2"/><circle cx="41" cy="166" r="2"/><circle cx="25" cy="164" r="2"/><circle cx="11" cy="156" r="2"/><circle cx="1" cy="143" r="2"/><circle cx="-3" cy="127" r="2"/><circle cx="-1" cy="111" r="2"/><circle cx="8" cy="97" r="2"/><circle cx="21" cy="88" r="2"/></g><g class="it-pince__boule"><circle cx="37" cy="125" r="28" fill="#fff"/><path d="M9 125a28 28 0 0 0 56 0z" fill="#ff5191"/><path d="M37 104l3 7 7 .5-5.5 4.5 2 7-6.5-4-6.5 4 2-7-5.5-4.5 7-.5z" fill="#ffc83d"/></g><g class="it-pince__chariot"><rect x="26" y="5" width="22" height="10" rx="3" fill="#e2394e"/><path class="it-pince__fil" d="M37 14v20" stroke="#2f4668" stroke-width="2.5"/><g class="it-pince__main" fill="none" stroke="#f4f6fa" stroke-width="5" stroke-linecap="round"><path d="M29 34h16" stroke-width="8"/><path class="g" d="M31 37c-20 2-26 18-17 33"/><path class="d" d="M43 37c20 2 26 18 17 33"/></g></g></svg></button>
```

```css
.it-pince { --on: #ffd02e; width: 190px; height: 190px; border-radius: 30px; }
.it-pince__boule, .it-pince__chariot { translate: 0; } .it-pince[aria-checked=true] :is(.it-pince__boule, .it-pince__chariot) { translate: 86px; }
.it-pince .it__piste { transition: fill .15s 1.35s; } .it-pince__lampes { fill: #ffb3bd; transition: fill .15s 1.35s; } .it-pince[aria-checked=true] .it-pince__lampes { fill: #fff6c9; }
.it-pince__fil { transform-origin: 0 14px; } .it-pince__main .g { transform-origin: 31px 37px; rotate: 22deg; } .it-pince__main .d { transform-origin: 43px 37px; rotate: -22deg; }
.it-pince[data-joue] { --de: 0px; --a: 86px; } .it-pince[data-joue=off] { --de: 86px; --a: 0px; }
.it-pince[data-joue] .it-pince__boule { animation: it-boule 1.75s linear; } .it-pince[data-joue] .it-pince__chariot { animation: it-chariot 1.75s linear; }
.it-pince[data-joue] .it-pince__main { animation: it-main 1.75s ease-in-out; } .it-pince[data-joue] .it-pince__fil { animation: it-fil 1.75s ease-in-out; }
.it-pince[data-joue] .g { animation: it-doigt 1.75s; --o: 22deg; } .it-pince[data-joue] .d { animation: it-doigt 1.75s; --o: -22deg; }
@keyframes it-chariot { 0%, 40% { translate: var(--de); animation-timing-function: ease-in-out; } 72%, 100% { translate: var(--a); } }
@keyframes it-main { 0%, 100% { translate: 0; } 20%, 26% { translate: 0 54px; } 40%, 80% { translate: 0; } }
@keyframes it-fil { 0%, 100% { scale: 1; } 20%, 26% { scale: 1 3.7; } 40%, 80% { scale: 1; } }
@keyframes it-doigt { 0%, 18% { rotate: var(--o); } 25%, 73% { rotate: 0deg; } 78%, 100% { rotate: var(--o); } }
@keyframes it-boule { 0%, 26% { translate: var(--de) 0; animation-timing-function: ease-in-out; } 40% { translate: var(--de) -54px; animation-timing-function: ease-in-out; } 72%, 74% { translate: var(--a) -54px; animation-timing-function: ease-in; } 86% { translate: var(--a) 0; animation-timing-function: ease-out; } 92% { translate: var(--a) -9px; animation-timing-function: ease-in; } 100% { translate: var(--a) 0; } }
```

```css demo
.stage { background: #abd9f2; }
```

**Pièges** : deux secondes, c'est long : l'état change tout de suite pour l'application, la scène n'est qu'un décor. À ne pas utiliser pour un réglage qu'on touche plus d'une fois.
