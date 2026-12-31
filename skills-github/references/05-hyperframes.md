# 05. HyperFrames

**Essayer** : ouvre la réponse.

**Tags** : création, image

**Quand** : faire une courte vidéo animée : présentation d'une application, sous-titres, titre, graphique.

**Ce qu'il fait** : Claude écrit la vidéo comme une page web, l'affiche en aperçu, puis la transforme en fichier MP4.

**Installer** : `npx skills add heygen-com/hyperframes`. À lancer dans un terminal.

**Dépôt** : [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)

**Auteur et licence** : HeyGen, Apache 2.0.

**Origine** : la même vidéo, troisième : 2 millions d'installations annoncées.

```html demo
<div class="conv"><p class="conv__toi">Fais une vidéo de 15 s qui présente mon appli de recettes</p><details><summary>Exemple de découpage</summary><ol><li>0 à 3 s : le titre</li><li>3 à 11 s : trois écrans</li><li>11 à 15 s : l'adresse</li></ol></details></div>
```

**Pièges** : demande Node.js 22.19 ou plus et FFmpeg pour créer le fichier. À l'installation, choisir « Core Skills ». Une version en ligne existe, avec un compte HeyGen.
