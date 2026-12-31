# 02. Frontend design

**Essayer** : compare avec ce que tu obtiens d'habitude.

**Tags** : création, mise en page

**Quand** : créer une page neuve qui ne ressemble pas à un modèle tout fait.

**Ce qu'il fait** : pousse Claude à partir du sujet, puis à faire des choix nets de couleurs, de police et de composition, au lieu de la page moyenne.

**Installer** : `npx skills add anthropics/skills --skill frontend-design`. À lancer dans un terminal.

**Dépôt** : [anthropics/skills, dossier frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design)

**Auteur et licence** : Anthropic, conditions dans le fichier LICENSE.txt du dossier.

**Origine** : la vidéo « Les 5 skills les plus installés de 2026 », cinquième : 1,3 million d'installations annoncées.

```html demo
<div class="conv"><p class="conv__toi"><b>/frontend-design</b> Refais la page d'accueil de mon café de nuit</p><details><summary>Exemple de direction</summary><p>Une horloge géante en fond, un titre : « On ferme quand il fait jour. », un seul bouton : « Voir la carte ».</p></details></div>
```

**Pièges** : il ose : dans un outil métier déjà habillé, il peut casser la cohérence. Lui dire de garder le système existant. Il guide le goût, il ne vérifie ni le contraste ni le téléphone : passer ensuite REGLE-25 et REGLE-26.
