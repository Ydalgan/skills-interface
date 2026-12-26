# Skills d'interface pour Claude

Du code HTML, CSS et JavaScript prêt à adapter, sans dépendance, que Claude applique quand on le lui demande.

- [animations-webapp](animations-webapp/SKILL.md) : 35 animations, codes ANIM-01 à ANIM-35.
- [regles-interface](regles-interface/SKILL.md) : 7 règles de design, codes REGLE-01 à REGLE-07.
- [affichages-tuiles](affichages-tuiles/SKILL.md) : 8 styles de tuiles, codes AFFICHAGE-01 à AFFICHAGE-08.

## Utiliser une seule fiche
Donner à Claude le lien de la fiche et celui du socle commun de son skill (`references/00-socle.md`), dont elle a besoin, puis dire où l'appliquer.

## Installer un skill entier
- **Claude Code** : copier le dossier du skill dans `~/.claude/skills/`.
- **Claude (web, ordinateur)** : compresser le dossier du skill en `.zip`, puis l'importer dans la partie Skills. L'exécution de code doit être activée.

Ensuite, demander par exemple : « mets ANIM-04 sur les filtres ».

Pour voir toutes les animations, télécharger puis ouvrir `animations-webapp/assets/demo.html`.
