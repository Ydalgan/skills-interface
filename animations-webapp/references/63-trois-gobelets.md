# 63. Trois gobelets

**Essayer** : touche la boule et suis le gobelet.

**Tags** : interrupteur, ludique

**Quand** : jeu, concours, réponse à découvrir, page 404.

**À dire à Claude** : « three cups toggle », comme au bonneteau : les gobelets tombent, se mélangent et rendent la boule de l'autre côté.

**Mouvement mesuré** : les gobelets tombent en 0,3 s, échangent leurs places deux fois, puis se lèvent ; la boule est passée à droite. 1,9 s en tout.

```html
<button class="it it-gobelets" type="button" role="switch" aria-checked="false" aria-label="Carte surprise"><svg viewBox="0 0 160 74" aria-hidden="true"><rect class="it__piste" width="160" height="74" rx="37"/><circle class="it-gobelets__boule" cx="37" cy="37" r="27" fill="#ff7560"/><g class="it-gobelets__jeu"><g class="b"><path d="M17 4h40l8 62H9z" fill="#ffbf33" stroke="#b97a08" stroke-width="1.5"/><path d="M14.5 24h45l1.3 9H13.200z" fill="#ec5f3b"/><path d="M5 64h64v9H5z" fill="#ffd977" stroke="#b97a08" stroke-width="1.5"/></g><g class="c"><path d="M17 4h40l8 62H9z" fill="#ffbf33" stroke="#b97a08" stroke-width="1.5"/><path d="M14.5 24h45l1.3 9H13.200z" fill="#ec5f3b"/><path d="M5 64h64v9H5z" fill="#ffd977" stroke="#b97a08" stroke-width="1.5"/></g><g class="a"><path d="M17 4h40l8 62H9z" fill="#ffbf33" stroke="#b97a08" stroke-width="1.5"/><path d="M14.5 24h45l1.3 9H13.200z" fill="#ec5f3b"/><path d="M5 64h64v9H5z" fill="#ffd977" stroke="#b97a08" stroke-width="1.5"/></g></g></svg></button>
```

```css
.it-gobelets { --on: #0acfb0; } .it-gobelets .it__piste { transition: fill .2s .9s; }
.it-gobelets__boule { transition: translate 0s .9s; } .it-gobelets[aria-checked=true] .it-gobelets__boule { translate: 86px; }
.it-gobelets__jeu { opacity: 0; translate: 0 -110px; transform-origin: 80px 0; } .it-gobelets[data-joue=off] .it-gobelets__jeu { scale: -1 1; }
.it-gobelets[data-joue] .it-gobelets__jeu { animation: it-tombe 1.9s; } .it-gobelets[data-joue] .a { animation: it-a 1.9s; } .it-gobelets[data-joue] .b { animation: it-b 1.9s; } .it-gobelets[data-joue] .c { animation: it-c 1.9s; }
.it-gobelets .a { translate: 0; } .it-gobelets .b { translate: 43px; } .it-gobelets .c { translate: 86px; }
@keyframes it-tombe { 0% { opacity: 1; translate: 0 -110px; animation-timing-function: ease-in; } 14%, 84% { opacity: 1; translate: 0; animation-timing-function: ease-in; } 98% { opacity: 1; translate: 0 -110px; } 100% { opacity: 0; translate: 0 -110px; } }
@keyframes it-a { 0%, 20% { translate: 0; } 42%, 50% { translate: 43px; } 32% { translate: 20px 7px; } 61% { translate: 65px 7px; } 72%, 100% { translate: 86px; } }
@keyframes it-b { 0%, 20% { translate: 43px; } 32% { translate: 22px -7px; } 42%, 100% { translate: 0; } }
@keyframes it-c { 0%, 50% { translate: 86px; } 61% { translate: 65px -7px; } 72%, 100% { translate: 43px; } }
```

```css demo
.stage { background: #94285a; padding-top: 40px; }
```

**Pièges** : pendant près de deux secondes l'état est caché : jamais pour un réglage important. Bloquer rien pour autant, un second toucher doit marcher.
