# 59. Pont-levis

**Essayer** : touche l'interrupteur, puis encore et regarde le bateau.

**Tags** : interrupteur, ludique

**Quand** : ouvrir une boutique, rendre une page publique, autoriser un accès.

**À dire à Claude** : « drawbridge toggle », la piste s'abaisse avant que le bouton passe.

**Mouvement mesuré** : les deux moitiés s'abaissent en 0,3 s, puis le bouton traverse en 0,4 s et le tablier devient orange. Au retour, le bouton passe d'abord, le pont se lève, et un petit bateau en profite.

```html
<button class="it it-pont" type="button" role="switch" aria-checked="false" aria-label="Boutique ouverte"><svg viewBox="-10 -26 180 146" aria-hidden="true"><g class="it-pont__bateau"><path d="M-8 98h30l-5 10H-3z" fill="#c9402e"/><path d="M7 96V66l14 26z" fill="#fff"/><path d="M5 96V72L-4 92z" fill="#f1d9b5"/></g><path d="M36 74h20l4 32H32zM104 74h20l4 32h-28z" fill="#a9a396"/><path d="M-10 104q10-6 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0 20 0v16h-180z" fill="#3f9fc6"/><g class="it-pont__g"><path d="M80 0H37a37 37 0 0 0 0 74h43z"/><g class="it-pont__clous"><circle cx="74" cy="10" r="1.5"/><circle cx="74" cy="28" r="1.5"/><circle cx="74" cy="46" r="1.5"/><circle cx="74" cy="64" r="1.5"/></g></g><g class="it-pont__d"><path d="M80 0h43a37 37 0 0 1 0 74H80z"/><g class="it-pont__clous"><circle cx="86" cy="10" r="1.5"/><circle cx="86" cy="28" r="1.5"/><circle cx="86" cy="46" r="1.5"/><circle cx="86" cy="64" r="1.5"/></g></g><g class="it__bouton"><circle cx="37" cy="37" r="31" fill="#fff"/><circle cx="37" cy="37" r="6" fill="none" stroke="#d3cfc6" stroke-width="2"/><path d="M37 33v8" stroke="#d3cfc6" stroke-width="2"/></g></svg></button>
```

```css
.it-pont { width: 200px; height: 162px; border-radius: 30px; }
.it-pont :is(.it-pont__g, .it-pont__d) > path { fill: #d0cabd; transition: fill .25s; } .it-pont[aria-checked=true] :is(.it-pont__g, .it-pont__d) > path { fill: #ff6129; transition-delay: .3s; } .it-pont__clous { fill: #0003; }
.it-pont__g, .it-pont__d { transition: rotate .4s cubic-bezier(.4, 0, .3, 1) .35s; } .it-pont__g { transform-origin: 40px 72px; rotate: -34deg; } .it-pont__d { transform-origin: 120px 72px; rotate: 34deg; }
.it-pont .it__bouton { transform-origin: 40px 72px; rotate: -34deg; transition: translate .35s ease-in-out, rotate .4s cubic-bezier(.4, 0, .3, 1) .35s; }
.it-pont[aria-checked=true] :is(.it-pont__g, .it-pont__d) { rotate: 0deg; transition: rotate .35s cubic-bezier(.5, 0, .5, 1.3); } .it-pont[aria-checked=true] .it__bouton { rotate: 0deg; transition: rotate .35s cubic-bezier(.5, 0, .5, 1.3), translate .4s ease-in-out .32s; }
.it-pont__bateau { translate: -40px; opacity: 0; } .it-pont[data-joue=off] .it-pont__bateau { animation: it-bateau 2.6s ease-in-out .8s; }
@keyframes it-bateau { 0% { translate: -20px; opacity: 0; } 12%, 88% { opacity: 1; } 50% { rotate: 1.5deg; } 100% { translate: 170px; opacity: 0; } }
```

```css demo
.stage { background: #cfeee0; }
```

**Pièges** : « fermé » montre un pont ouvert : bien écrire l'état à côté. Pour couper un accès à d'autres personnes, demander confirmation.
