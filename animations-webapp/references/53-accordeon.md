# 53. Accordéon de papier

**Essayer** : touche l'interrupteur.

**Tags** : interrupteur, ludique

**Quand** : réglage qui dévoile des options, un mode avancé, un contenu plié.

**À dire à Claude** : « unfold », du papier plié s'ouvre derrière le bouton.

**Mouvement mesuré** : les plis partent serrés contre le bord gauche et s'étirent avec le bouton, en 0,45 s. Au retour ils se tassent.

```html
<button class="it it-plis" type="button" role="switch" aria-checked="false" aria-label="Options avancées"><svg viewBox="0 0 160 74" aria-hidden="true"><defs><clipPath id="it-plis-c"><rect x="5" y="5" width="150" height="64" rx="32"/></clipPath></defs><rect class="it__piste" width="160" height="74" rx="37"/><g clip-path="url(#it-plis-c)"><g class="it-plis__papier"><path d="M5.0 5L18.2 9V65L5.0 69z" fill="#e4d3ff"/><path d="M18.2 9L31.4 5V69L18.2 65z" fill="#b793f0"/><path d="M31.4 5L44.6 9V65L31.4 69z" fill="#e4d3ff"/><path d="M44.6 9L57.8 5V69L44.6 65z" fill="#b793f0"/><path d="M57.8 5L71.0 9V65L57.8 69z" fill="#e4d3ff"/><path d="M71.0 9L84.2 5V69L71.0 65z" fill="#b793f0"/><path d="M84.2 5L97.4 9V65L84.2 69z" fill="#e4d3ff"/><path d="M97.4 9L110.6 5V69L97.4 65z" fill="#b793f0"/><path d="M110.6 5L123.8 9V65L110.6 69z" fill="#e4d3ff"/><path d="M123.8 9L137.0 5V69L123.8 65z" fill="#b793f0"/></g></g><circle class="it__bouton" cx="37" cy="37" r="32" fill="#fff"/></svg></button>
```

```css
.it-plis { --on: #2c1650; }
.it-plis .it__bouton, .it-plis__papier { transition: translate .45s var(--it-doux), scale .45s var(--it-doux), opacity .15s; }
.it-plis__papier { transform-origin: 5px 0; scale: .12 1; opacity: 0; } .it-plis[aria-checked=true] .it-plis__papier { scale: 1; opacity: 1; }
```

```css demo
.stage { background: #f6f6f3; transition: background .4s; } .stage:has([aria-checked=true]) { background: #c3a0fb; }
```

**Pièges** : les plis ne disent pas « activé » à eux seuls : garder aussi le changement de couleur de la piste.
