# 50. Étreinte

**Essayer** : touche l'interrupteur.

**Tags** : interrupteur

**Quand** : réglage fin dans une page épurée, quand un interrupteur classique paraît trop lourd.

**À dire à Claude** : « squeeze », la piste serre le bouton et le suit.

**Mouvement mesuré** : la piste est un simple trait, renflé autour du bouton. En traversant, le bouton s'aplatit en ovale et la bosse voyage avec lui, en 0,4 s.

```html
<button class="it it-etreinte" type="button" role="switch" aria-checked="false" aria-label="Mode calme"><svg viewBox="0 0 160 74" aria-hidden="true"><defs><filter id="it-colle" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="6"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 22 -9"/></filter></defs><g filter="url(#it-colle)" class="it__piste"><rect x="4" y="27" width="152" height="20" rx="10"/><g class="it__bouton"><circle class="it-etreinte__pate" cx="37" cy="37" r="36"/></g></g><g class="it__bouton"><circle class="it-etreinte__pate" cx="37" cy="37" r="28" fill="#fff"/></g></svg></button>
```

```css
.it-etreinte { --on: #560a1c; }
.it-etreinte .it__bouton { transition: translate .42s cubic-bezier(.6, 0, .2, 1); }
.it-etreinte__pate { transform-origin: 37px 37px; }
.it-etreinte[data-joue] .it-etreinte__pate { animation: it-etreinte .42s ease-in-out; }
@keyframes it-etreinte { 45% { scale: 1.3 .72; } 80% { scale: .95 1.04; } }
```

```css demo
.stage { background: #f6f6f3; transition: background .4s; } .stage:has([aria-checked=true]) { background: #ff94a2; }
```

**Pièges** : la piste fine se voit mal en gris pâle : garder un contraste de 3:1 avec le fond. Toute la hauteur reste cliquable, pas seulement le trait.
