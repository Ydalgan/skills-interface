---
name: affichages-tuiles
description: Styles d'affichage de tuiles et de widgets pour applications web, tableaux de bord, écrans muraux et pages d'accueil, avec code testé (tableau de bord sombre à accents lumineux, couleur du ciel, cadre photo, affiche géante, aplats bord à bord, verre dépoli, mosaïque de couleurs, encre et papier, hublot plein cadre, produit en vedette, chiffres en points lumineux, typographie modulaire, titre en rébus, verre cannelé, glassmorphism, style Apple et Liquid Glass, hauts de page en escalier, éditorial, en apesanteur, bento découpé ou arc lumineux). À utiliser dès qu'on crée ou relooke des tuiles, des cartes, des widgets, un dashboard, un kiosque, un panneau d'affichage ou un haut de page (hero), qu'on demande un autre look, un thème, une ambiance ou une présentation différente des tuiles, ou quand l'utilisateur cite un code comme AFFICHAGE-01.
---

# Affichages

Vingt et une façons d'habiller une page. Les huit premières habillent les mêmes tuiles : fond, couleurs, arrondis, typographie et manière de présenter l'information. Le placement des tuiles dans la page n'est pas concerné : garder celui du projet. Les fiches 09 à 21 sont des styles de page ou de titre, avec leur propre contenu. Pour les mouvements, voir le skill `animations-webapp` ; pour doser couleurs et arrondis, `regles-interface`.

## Choisir

| Besoin | Fiche | Outil métier | Site vitrine |
|---|---|---|---|
| Surveiller des mesures, le jour comme la nuit | [AFFICHAGE-01 Tableau de bord sombre](references/01-tableau-de-bord-sombre.md) | oui | avec retenue |
| Donner une ambiance qui suit la journée | [AFFICHAGE-02 Couleur du ciel](references/02-couleur-du-ciel.md) | oui | oui |
| Mettre une photo en valeur | [AFFICHAGE-03 Cadre photo](references/03-cadre-photo.md) | non | oui |
| Lire une seule information de très loin | [AFFICHAGE-04 Affiche](references/04-affiche.md) | non | oui |
| Montrer beaucoup de choses sans encombrer | [AFFICHAGE-05 Aplats bord à bord](references/05-aplats-bord-a-bord.md) | oui | avec retenue |
| Poser des tuiles sur un fond coloré | [AFFICHAGE-06 Glassmorphism](references/06-verre-depoli.md) | avec retenue | oui |
| Reconnaître chaque tuile à sa couleur | [AFFICHAGE-07 Mosaïque de couleurs](references/07-mosaique-de-couleurs.md) | avec retenue | oui |
| Rester sobre, imprimable ou sur écran à encre | [AFFICHAGE-08 Encre et papier](references/08-encre-et-papier.md) | oui | oui |
| Plonger dans un lieu ou un trajet | [AFFICHAGE-09 Hublot](references/09-hublot.md) | avec retenue | oui |
| Vendre un objet par son image | [AFFICHAGE-10 Produit en vedette](references/10-produit-en-vedette.md) | non | oui |
| Faire d'un chiffre le décor | [AFFICHAGE-11 Points lumineux](references/11-points-lumineux.md) | avec retenue | oui |
| Écrire un titre qu'on n'oublie pas | [AFFICHAGE-12 Rébus](references/12-rebus.md) | non | oui |
| Adoucir une image sans la flouter | [AFFICHAGE-13 Glassmorphism cannelé](references/13-verre-cannele.md) | non | oui |
| Faire d'un mot une image | [AFFICHAGE-14 Typographie modulaire](references/14-typographie-modulaire.md) | non | oui |
| Poser une phrase devant un décor en 3D | [AFFICHAGE-15 Glassmorphism en volume](references/15-glassmorphism-en-volume.md) | non | oui |
| Présenter simplement, avec beaucoup de vide | [AFFICHAGE-16 Style Apple](references/16-style-apple.md) | oui | oui |
| Ouvrir un site de service avec sobriété | [AFFICHAGE-17 Escalier](references/17-escalier.md) | non | oui |
| Présenter un objet comme dans un magazine | [AFFICHAGE-18 Colonne éditoriale](references/18-colonne-editoriale.md) | non | oui |
| Faire rêver autour d'un produit | [AFFICHAGE-19 Produit en apesanteur](references/19-produit-en-apesanteur.md) | non | oui |
| Montrer un produit sous plusieurs angles | [AFFICHAGE-20 Bento découpé](references/20-bento-decoupe.md) | non | oui |
| Lancer une marque avec un seul mot | [AFFICHAGE-21 Arc lumineux](references/21-arc-lumineux.md) | non | oui |

L'utilisateur choisit dans sa webapp « Skills » et désigne un affichage par son code ou son nom. Un code vaut décision : l'appliquer. Ces codes sont définitifs : ne jamais les renuméroter ni les réattribuer.

## Procéder

1. Relever les tuiles du projet, leur contenu et leurs états (vide, en attente, erreur, sélectionné). Ils doivent tous exister dans le nouveau style.
2. Lire `references/00-socle.md`, puis la seule fiche choisie.
3. Reprendre les variables du projet quand il en a, et leur donner les valeurs de la fiche. Ne pas ajouter les classes `tb` et `tu` à côté d'un système existant.
4. Garder la grille et l'ordre des tuiles. Si une fiche demande une autre disposition (03, 04, 09, 10, 17 à 21), le dire avant de déplacer quoi que ce soit.
5. Un seul affichage par page. Un même site peut en avoir deux, par exemple 05 dans la journée et 03 en veille.

## Trouver le bon mot

L'utilisateur décrit souvent un style sans connaître son nom. Traduire, puis citer la fiche : « texte avec des images dedans » → rébus (12) ; « lignes en verre », « vitre striée » → verre cannelé (13) ; « effet vitre », « flou derrière » → glassmorphism (06 pour des tuiles, 15 pour une vitre claire devant des volumes) ; « texte pixelisé », « lettres en cubes » → typographie modulaire (14) ; « comme un panneau de gare » → points lumineux (11) ; « comme Apple », « épuré », « widgets iPhone », « Liquid Glass » → style Apple (16) ; « hero section », « haut de page » → 17 à 21 (escalier, éditorial, produit qui flotte, blocs en biais, arc de lumière) ; « image plein écran » → plein cadre (03, 09).

## Vérifier

- Texte lisible : contraste d'au moins 4,5:1, ou 3:1 pour les gros chiffres, dans tous les états de couleur.
- Tuiles essayées avec un titre très long, sans donnée, et à la largeur d'un téléphone.
- La couleur n'est jamais seule à porter une information.
- Sur une tablette modeste, défilement fluide : retirer d'abord les flous et les ombres.
