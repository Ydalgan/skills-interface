---
name: regles-interface
description: Règles de design d'interface pour applications web, avec formules et code testé (couleurs 60-30-10, test des yeux plissés, coins imbriqués concentriques, fréquence d'usage et animation, loi de Fitts pour la taille des boutons, loi de Hick pour le nombre de choix, seuil de Doherty et réponse immédiate). À utiliser dès qu'on crée, améliore ou relit l'écran d'une webapp ou d'un site, qu'on choisit des couleurs, des arrondis, des tailles de boutons, le contenu d'un menu, ou quand l'utilisateur trouve l'interface trop colorée, brouillonne, lente, difficile à utiliser ou « faite par l'IA », ou quand il cite un code comme REGLE-03.
---

# Règles d'interface

Des règles courtes à appliquer pendant la conception, et une liste de contrôle pour relire un écran. Pour les mouvements, voir le skill `animations-webapp`.

## Choisir

| Besoin | Fiche | Outil métier | Site vitrine |
|---|---|---|---|
| Choisir et doser les couleurs | [REGLE-01 Couleurs 60-30-10](references/01-couleurs-60-30-10.md) | oui | oui |
| Vérifier qu'une action ressort | [REGLE-02 Test des yeux plissés](references/02-yeux-plisses.md) | oui | oui |
| Arrondir un élément dans un autre | [REGLE-03 Coins concentriques](references/03-coins-concentriques.md) | oui | oui |
| Décider s'il faut animer | [REGLE-04 Plus c'est fréquent, moins ça bouge](references/04-frequence.md) | oui | oui |
| Rendre un bouton facile à atteindre | [REGLE-05 Grand et proche](references/05-grand-et-proche.md) | oui | oui |
| Alléger un menu trop long | [REGLE-06 Moins de choix](references/06-moins-de-choix.md) | oui | oui |
| Donner une impression de rapidité | [REGLE-07 Répondre tout de suite](references/07-repondre-tout-de-suite.md) | oui | oui |

L'utilisateur choisit dans sa webapp « Skills » et désigne une règle par son code ou son nom. Un code vaut décision : l'appliquer. Ces codes sont définitifs : ne jamais les renuméroter ni les réattribuer.

## Procéder

1. Regarder les variables, composants et habitudes du projet. Une règle s'applique au système existant, elle ne le remplace pas.
2. Lire seulement les fiches utiles.
3. Quand deux règles se contredisent, l'accessibilité passe avant (contraste, taille des cibles, clavier), puis la lisibilité, puis le style.

## Relire un écran

- Une seule action principale, reconnaissable en plissant les yeux (01, 02).
- Des arrondis imbriqués qui partagent le même centre (03).
- Rien d'animé dans ce qui se répète des dizaines de fois par jour (04).
- Des cibles d'au moins 44 px, l'action principale près de l'endroit où l'on est (05).
- Pas plus de quatre ou cinq choix visibles à la fois (06).
- Une réponse visible en moins de 400 ms à chaque geste (07).

Annoncer les écarts trouvés avec l'endroit et la correction, sans tout refaire d'office.
