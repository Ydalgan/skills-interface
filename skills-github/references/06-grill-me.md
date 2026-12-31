# 06. Grill me

**Essayer** : ouvre les questions.

**Tags** : création

**Quand** : avant de lancer un projet encore flou : Claude pose les questions au lieu de deviner.

**Ce qu'il fait** : interroge par séries, chaque question avec sa réponse conseillée, jusqu'à ce que tout soit décidé. Rien n'est fait avant l'accord.

**Installer** : `npx skills add mattpocock/skills --skill grill-me grilling`. À lancer dans un terminal.

**Dépôt** : [mattpocock/skills, dossier grill-me](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me)

**Auteur et licence** : Matt Pocock, MIT.

**Origine** : la même vidéo, quatrième : 1,8 million d'installations annoncées.

```html demo
<div class="conv"><p class="conv__toi"><b>/grill-me</b> Je veux lancer une newsletter</p><details><summary>Exemple de questions</summary><p><b>1. Pour qui ?</b> Conseil : ceux qui débutent.<br><b>2. Quel rythme ?</b> Conseil : une par semaine.</p></details></div>
```

**Pièges** : `grill-me` ne fait qu'appeler `grilling` : installer les deux. Trop long pour une petite retouche. Répondre « oui » accepte le conseil : lire avant.
