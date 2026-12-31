# 03. Find skills

**Essayer** : regarde le genre de réponse qu'il donne.

**Tags** : création

**Quand** : on se demande si un skill existe déjà pour une tâche.

**Ce qu'il fait** : cherche dans l'annuaire [skills.sh](https://skills.sh) et propose des skills à installer, avec leur dépôt.

**Installer** : `npx skills add vercel-labs/skills --skill find-skills`. À lancer dans un terminal.

**Dépôt** : [vercel-labs/skills, dossier find-skills](https://github.com/vercel-labs/skills/tree/main/skills/find-skills)

**Auteur et licence** : Vercel, MIT.

**Origine** : la même vidéo, premier : 4,9 millions d'installations annoncées.

```html demo
<div class="conv"><p class="conv__toi"><b>/find-skills</b> auditer mon référencement</p><details><summary>Exemple de réponse</summary><p><b>seo-audit</b><br>coreyhaines31/marketingskills<br>À relire avant de l'installer.</p></details></div>
```

**Pièges** : beaucoup d'installations ne veut pas dire sûr. Ouvrir le dépôt et lire le skill avant d'accepter. L'outil `skills` demande Node.js 22.20 ou plus et envoie des statistiques anonymes ; `DISABLE_TELEMETRY=1` les coupe.
