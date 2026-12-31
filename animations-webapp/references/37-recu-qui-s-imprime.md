# 37. Reçu qui s'imprime

**Essayer** : clique sur « Payer ».

**Tags** : confirmation, ludique

**Quand** : fin d'un paiement, d'une réservation, d'une commande ou d'un export : un moment rare, qui mérite une preuve à garder.

**Mouvement mesuré** : la machine reste en place, le texte passe de « commande en cours » à « impression », puis le reçu sort de la fente vers le bas. Ici il avance par petits à-coups, comme une vraie imprimante, en 1,1 s ; pour un mouvement lisse, remplacer `steps(16)` par `var(--fx-out)`.

**Origine** : « Receipt Printer » de [dqnamo.com/lab](https://dqnamo.com/lab/receipt-printer), qui propose les deux avances. Le code est réécrit sans React ni bibliothèque.

```html
<div class="fx-recu" data-etat="pret">
  <div class="fx-recu__machine"><p><span>Abonnement annuel</span><b>96,00 €</b></p><button class="fx-focus" type="button">Payer</button><p role="status"></p></div>
  <div class="fx-recu__fente"><div class="fx-recu__papier">
    <p><b>Abonnement</b><b>80,00 €</b></p><p><span>TVA 20 %</span><span>16,00 €</span></p>
    <p class="fx-recu__total"><b>Total payé</b><b>96,00 €</b></p><p><span>N° 2048</span><span>27/12/2026</span></p>
  </div></div>
</div>
```

```css
.fx-recu { width: min(270px, 100%); }
.fx-recu p { display: flex; justify-content: space-between; margin: 0; }
.fx-recu__machine { position: relative; z-index: 1; display: grid; gap: 8px; padding: 14px 14px 20px; border-radius: 16px; background: linear-gradient(#34363b, #1b1c1f); color: #fff; box-shadow: 0 8px 16px -8px rgb(0 0 0 / .6); font-size: 14px; }
.fx-recu__machine::after { content: ""; position: absolute; inset: auto 12px 7px; height: 5px; border-radius: 9px; background: #000; }
.fx-recu__machine button { min-height: 44px; border: 0; border-radius: 10px; background: #fff; color: #16181d; font: inherit; font-weight: 600; cursor: pointer; }
.fx-recu__machine [role=status] { min-height: 44px; align-items: center; }
.fx-recu[data-etat=pret] [role=status], .fx-recu:not([data-etat=pret]) .fx-recu__machine button { display: none; }
.fx-recu__fente { margin: -10px 22px 0; overflow: hidden; }
.fx-recu__papier { display: grid; gap: 5px; padding: 22px 14px 18px; background: #fff; color: #16181d; font: 13px/1.35 ui-monospace, Menlo, Consolas, monospace; translate: 0 -101%; visibility: hidden; clip-path: polygon(0 0, 100% 0, 100% calc(100% - 6px), 95% 100%, 90% calc(100% - 6px), 85% 100%, 80% calc(100% - 6px), 75% 100%, 70% calc(100% - 6px), 65% 100%, 60% calc(100% - 6px), 55% 100%, 50% calc(100% - 6px), 45% 100%, 40% calc(100% - 6px), 35% 100%, 30% calc(100% - 6px), 25% 100%, 20% calc(100% - 6px), 15% 100%, 10% calc(100% - 6px), 5% 100%, 0 calc(100% - 6px)); }
.fx-recu__total { padding: 6px 0; border-block: 1px dashed #8a8f98; }
.fx-recu:is([data-etat=impression], [data-etat=fini]) .fx-recu__papier { translate: 0 0; visibility: visible; transition: translate 1.1s steps(16); }
@media (prefers-reduced-motion: reduce) { .fx-recu .fx-recu__papier { transition: none !important; } }
```

```js
function initRecu(root = document) {
  root.querySelectorAll('.fx-recu').forEach(el => {
    const statut = el.querySelector('[role=status]'), passer = (etat, texte) => { el.dataset.etat = etat; statut.textContent = texte; };
    el.querySelector('button').addEventListener('click', async () => {
      if (el.dataset.etat !== 'pret') return;
      passer('envoi', 'Paiement en cours…');
      try { await fxAction(el); } catch { passer('pret', ''); el.dispatchEvent(new CustomEvent('fx:erreur', { bubbles: true })); return; }
      passer('impression', 'Impression du reçu…');
      setTimeout(() => passer('fini', '✓ Payé'), fxMs(1150));
    });
  });
}
```

```js demo
document.querySelector('.fx-recu').addEventListener('fx:action', e => {
  e.detail.waitUntil(new Promise(r => setTimeout(r, 1000)));
  setTimeout(() => { e.target.dataset.etat = 'pret'; }, 6000);
});
```

**Pièges** : le reçu ne sort qu'après la réponse du serveur, jamais avant. Écouter `fx:erreur` pour expliquer un refus. Les montants viennent du serveur. Prévoir un vrai reçu à télécharger : celui-ci n'est qu'à l'écran.
