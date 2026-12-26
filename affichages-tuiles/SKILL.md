---
name: affichages-tuiles
description: Styles d'affichage de tuiles et de widgets pour applications web, tableaux de bord, écrans muraux et pages d'accueil, avec code testé (tableau de bord sombre à accents lumineux, couleur du ciel, cadre photo, affiche géante, aplats bord à bord, verre dépoli, mosaïque de couleurs, encre et papier). À utiliser dès qu'on crée ou relooke des tuiles, des cartes, des widgets, un dashboard, un kiosque ou un panneau d'affichage, qu'on demande un autre look, un thème, une ambiance ou une présentation différente des tuiles, ou quand l'utilisateur cite un code comme AFFICHAGE-01.
---

# Affichages

Huit façons d'habiller les mêmes tuiles : fond, couleurs, arrondis, typographie et manière de présenter l'information. Le placement des tuiles dans la page n'est pas concerné : garder celui du projet. Pour les mouvements, voir le skill `animations-webapp` ; pour doser couleurs et arrondis, `regles-interface`.

## Choisir

| Besoin | Fiche | Outil métier | Site vitrine |
|---|---|---|---|
| Surveiller des mesures, le jour comme la nuit | [AFFICHAGE-01 Tableau de bord sombre](references/01-tableau-de-bord-sombre.md) | oui | avec retenue |
| Donner une ambiance qui suit la journée | [AFFICHAGE-02 Couleur du ciel](references/02-couleur-du-ciel.md) | oui | oui |
| Mettre une photo en valeur | [AFFICHAGE-03 Cadre photo](references/03-cadre-photo.md) | non | oui |
| Lire une seule information de très loin | [AFFICHAGE-04 Affiche](references/04-affiche.md) | non | oui |
| Montrer beaucoup de choses sans encombrer | [AFFICHAGE-05 Aplats bord à bord](references/05-aplats-bord-a-bord.md) | oui | avec retenue |
| Poser des tuiles sur un fond coloré | [AFFICHAGE-06 Verre dépoli](references/06-verre-depoli.md) | avec retenue | oui |
| Reconnaître chaque tuile à sa couleur | [AFFICHAGE-07 Mosaïque de couleurs](references/07-mosaique-de-couleurs.md) | avec retenue | oui |
| Rester sobre, imprimable ou sur écran à encre | [AFFICHAGE-08 Encre et papier](references/08-encre-et-papier.md) | oui | oui |

L'utilisateur choisit dans sa webapp « Skills » et désigne un affichage par son code ou son nom. Un code vaut décision : l'appliquer. Ces codes sont définitifs : ne jamais les renuméroter ni les réattribuer.

## Procéder

1. Relever les tuiles du projet, leur contenu et leurs états (vide, en attente, erreur, sélectionné). Ils doivent tous exister dans le nouveau style.
2. Lire `references/00-socle.md`, puis la seule fiche choisie.
3. Reprendre les variables du projet quand il en a, et leur donner les valeurs de la fiche. Ne pas ajouter les classes `tb` et `tu` à côté d'un système existant.
4. Garder la grille et l'ordre des tuiles. Si une fiche demande une autre disposition (03, 04), le dire avant de déplacer quoi que ce soit.
5. Un seul affichage par page. Un même site peut en avoir deux, par exemple 05 dans la journée et 03 en veille.

## Vérifier

- Texte lisible : contraste d'au moins 4,5:1, ou 3:1 pour les gros chiffres, dans tous les états de couleur.
- Tuiles essayées avec un titre très long, sans donnée, et à la largeur d'un téléphone.
- La couleur n'est jamais seule à porter une information.
- Sur une tablette modeste, défilement fluide : retirer d'abord les flous et les ombres.
