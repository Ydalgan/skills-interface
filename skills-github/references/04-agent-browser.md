# 04. Agent browser

**Essayer** : ouvre la réponse.

**Tags** : création

**Quand** : Claude Code doit aller sur un site : remplir un formulaire, vérifier une page en ligne, prendre une capture.

**Ce qu'il fait** : donne à Claude son propre navigateur, piloté en ligne de commande, sans occuper le tien.

**Installer** : `npm install -g agent-browser` puis `agent-browser install` puis `npx skills add vercel-labs/agent-browser`. À lancer dans un terminal.

**Dépôt** : [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)

**Auteur et licence** : Vercel, Apache 2.0.

**Origine** : la même vidéo, deuxième : 2,2 millions d'installations annoncées.

```html demo
<div class="conv"><p class="conv__toi">Vérifie que le formulaire de contact marche en ligne</p><details><summary>Exemple de compte rendu</summary><ol><li>Page ouverte</li><li>Formulaire rempli</li><li>Erreur : le champ téléphone refuse les espaces</li></ol></details></div>
```

**Pièges** : inutile dans l'application Claude pour ordinateur, qui a déjà un navigateur intégré ; ce skill demande pourtant à Claude de le préférer aux autres. Il télécharge un Chrome. Une page web peut contenir des ordres destinés à l'IA : ne pas le laisser agir seul sur un compte connecté.
