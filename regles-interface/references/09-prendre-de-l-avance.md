# 09. Prendre de l'avance

**Essayer** : tape « latte » lettre par lettre.

**Tags** : performance

**Quand** : une attente est prévisible. L'application travaille pendant que l'utilisateur lit, écrit ou choisit, et le résultat est déjà là quand il le demande.

**Règle** : chercher pendant la frappe, sans attendre « Entrée » ; envoyer un fichier dès qu'il est choisi, pendant que l'on écrit la légende ; charger la page suivante quand la souris approche du lien, ou le prochain élément du fil avant qu'il n'arrive à l'écran.

**À combiner** : ANIM-05 à la place d'une roue qui tourne, REGLE-07 pour les gestes simples, REGLE-08 pour des mouvements courts.

**À dire à Claude** : « debounce la recherche et annule les anciennes requêtes », « prefetch au survol ou au toucher ».

```html
<div class="fx-avance demo-boite">
  <input type="search" placeholder="Rechercher" aria-label="Rechercher une boisson" autocomplete="off">
  <ul></ul><p role="status">Tape une lettre</p>
</div>
```

```css
.fx-avance[aria-busy=true] ul { opacity: .55; }
```

```js
// Une recherche par pause de 120 ms ; la réponse d'une frappe dépassée est abandonnée.
function chercherEnTapant(champ, chercher, afficher, erreur = console.error) {
  let minuterie, controle;
  champ.addEventListener('input', () => {
    clearTimeout(minuterie); controle?.abort();
    minuterie = setTimeout(async () => {
      const { signal } = controle = new AbortController();
      try { const r = await chercher(champ.value.trim(), signal); if (!signal.aborted) afficher(r); }
      catch (e) { if (!signal.aborted) erreur(e); }
    }, 120);
  });
}
// L'envoi part au choix du fichier ; « Publier » n'attend que ce qui reste.
function envoyerDesLeChoix(champFichier, envoyer) {
  let envoi;
  champFichier.addEventListener('change', () => { envoi = envoyer(champFichier.files[0]); envoi.catch(() => {}); });
  return () => envoi; // await dans le bouton « Publier » : l'erreur ressort ici
}
// Page suivante demandée à l'approche du lien, une seule fois.
function precharger(lien) {
  lien.addEventListener('pointerenter', () => document.head.append(Object.assign(document.createElement('link'), { rel: 'prefetch', href: lien.href })), { once: true });
}
```

```css demo
.fx-avance { width: min(290px, 100%); height: 244px; }
.fx-avance input { width: 100%; min-height: 44px; padding: 0 12px; border: 1.5px solid #c9ced6; border-radius: 10px; font: inherit; }
.fx-avance ul { margin: 8px 0 0; padding: 0; list-style: none; } .fx-avance li { padding: 6px 4px; }
.fx-avance p { margin: 6px 4px 0; color: #5b616c; font-size: 14px; }
```

```js demo
(() => {
  const boite = document.querySelector('.fx-avance'), liste = boite.querySelector('ul'), statut = boite.querySelector('p');
  const carte = ['Latte macchiato', 'Latte vanille', 'Latte glacé', 'Cappuccino', 'Chocolat chaud', 'Expresso', 'Thé vert', 'Thé glacé'];
  const chercher = q => new Promise(r => setTimeout(() => r(q ? carte.filter(x => x.toLowerCase().includes(q.toLowerCase())).slice(0, 4) : null), 150));
  chercherEnTapant(boite.querySelector('input'), chercher, r => {
    liste.replaceChildren(...(r ?? []).map(t => Object.assign(document.createElement('li'), { textContent: t })));
    statut.textContent = !r ? 'Tape une lettre' : r.length ? '' : 'Aucune boisson trouvée';
  });
})();
```

**Pièges** : précharger consomme les données de l'utilisateur : rien de lourd, et rien si `navigator.connection?.saveData` est vrai. Ne jamais précharger un lien qui agit (déconnexion, suppression). Un fichier envoyé d'avance puis abandonné doit être effacé du serveur.
