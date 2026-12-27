---
name: regles-interface
description: Règles de design d'interface pour applications web, avec code testé : couleurs, coins, tailles de texte, grille de 8, alignement, gris et ombres teintés, animation, taille des boutons, menus, vitesse ressentie, attente, formulaires et validation, longs numéros, raccourcis, palette Ctrl K, annulation, enregistrement automatique, édition dans un tableau, reprise, écran vide, cache, listes virtualisées, images et polices rapides, mot de passe, gestes de téléphone, squircle, téléphone, lisibilité, aperçu de lien, et retrait du style « généré par l'IA » (unslop). À utiliser dès qu'on crée, améliore, polit ou relit l'écran d'une webapp ou d'un site, un formulaire, un tableau ou un menu, avant une mise en ligne, ou quand l'utilisateur trouve l'interface trop colorée, brouillonne, lente, difficile à utiliser ou « faite par l'IA », ou quand il cite un code comme REGLE-03.
---

# Règles d'interface

Des règles courtes à appliquer pendant la conception, et une liste de contrôle pour relire un écran. Pour les mouvements, voir le skill `animations-webapp` ; pour l'habillage des tuiles, `affichages-tuiles`.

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
| Régler une ouverture et une fermeture | [REGLE-08 Mouvement en cinq réglages](references/08-mouvement-en-cinq-reglages.md) | oui | oui |
| Supprimer une attente prévisible | [REGLE-09 Prendre de l'avance](references/09-prendre-de-l-avance.md) | oui | oui |
| Rendre une attente supportable | [REGLE-10 Dire ce qui se passe](references/10-dire-ce-qui-se-passe.md) | oui | oui |
| Saisir un téléphone, un IBAN, un code | [REGLE-11 Grouper les longs numéros](references/11-grouper-les-longs-numeros.md) | oui | oui |
| Éviter les erreurs de formulaire | [REGLE-12 Valider pendant la saisie](references/12-valider-pendant-la-saisie.md) | oui | oui |
| Aider à travailler au clavier | [REGLE-13 Montrer les raccourcis](references/13-montrer-les-raccourcis.md) | oui | non |
| Aller partout sans chercher | [REGLE-14 Tout trouver avec Ctrl K](references/14-tout-trouver-avec-ctrl-k.md) | oui | non |
| Remplacer « Êtes-vous sûr ? » | [REGLE-15 Annuler plutôt que confirmer](references/15-annuler-plutot-que-confirmer.md) | oui | oui |
| Ne jamais perdre un texte | [REGLE-16 Enregistrer tout seul](references/16-enregistrer-tout-seul.md) | oui | non |
| Corriger une valeur dans un tableau | [REGLE-17 Modifier sur place](references/17-modifier-sur-place.md) | oui | non |
| Rouvrir l'application au bon endroit | [REGLE-18 Reprendre où l'on était](references/18-reprendre-ou-l-on-etait.md) | oui | avec retenue |
| Réussir le premier lancement | [REGLE-19 Exemple déjà rempli](references/19-exemple-deja-rempli.md) | oui | avec retenue |
| Faire ressortir l'information clé | [REGLE-20 Un chiffre, quatre tailles](references/20-un-chiffre-quatre-tailles.md) | oui | oui |
| Espacer et aligner | [REGLE-21 Grille de 8](references/21-grille-de-huit.md) | oui | oui |
| Accorder gris et ombres au fond | [REGLE-22 Gris et ombres teintés](references/22-gris-et-ombres-teintes.md) | oui | oui |
| Fondre une image ou un groupe | [REGLE-23 Fondus propres](references/23-fondus-propres.md) | oui | oui |
| Corriger un bord qui paraît faux | [REGLE-24 Alignement optique](references/24-alignement-optique.md) | oui | oui |
| Tenir sur un petit écran | [REGLE-25 Solide sur téléphone](references/25-solide-sur-telephone.md) | oui | oui |
| Éviter les erreurs de lecture | [REGLE-26 Lisible par tous](references/26-lisible-par-tous.md) | oui | oui |
| Soigner l'aperçu d'un lien envoyé | [REGLE-27 Prêt à partager](references/27-pret-a-partager.md) | avec retenue | oui |
| Relooker un écran « fait par l'IA » | [REGLE-28 Enlever l'air d'IA](references/28-enlever-l-air-d-ia.md) | oui | oui |
| Ouvrir sans écran vide | [REGLE-29 Cache d'abord](references/29-cache-d-abord.md) | oui | oui |
| Afficher des milliers de lignes | [REGLE-30 Longues listes](references/30-longues-listes.md) | oui | avec retenue |
| Gagner 100 ms à chaque appui | [REGLE-31 Agir dès l'appui](references/31-agir-des-l-appui.md) | avec retenue | avec retenue |
| Faire patienter devant une photo | [REGLE-32 Image floue d'abord](references/32-image-floue-d-abord.md) | oui | oui |
| Alléger les photos | [REGLE-33 Images à la bonne taille](references/33-images-a-la-bonne-taille.md) | oui | oui |
| Empêcher le texte de bouger | [REGLE-34 Police sans saut](references/34-police-sans-saut.md) | oui | oui |
| Aider à taper un mot de passe | [REGLE-35 Dernière lettre visible](references/35-derniere-lettre-visible.md) | oui | oui |
| Revenir au début d'une liste | [REGLE-36 Toucher en haut pour remonter](references/36-toucher-en-haut-pour-remonter.md) | oui | oui |
| Pardonner un toucher imprécis | [REGLE-37 Zone qui s'agrandit](references/37-zone-qui-s-agrandit.md) | oui | avec retenue |
| Annuler d'un geste sur téléphone | [REGLE-38 Secouer pour annuler](references/38-secouer-pour-annuler.md) | avec retenue | non |
| Centrer un bouton lecture | [REGLE-39 Triangle de lecture centré](references/39-triangle-de-lecture-centre.md) | oui | oui |
| Adoucir un grand arrondi | [REGLE-40 Coins squircle](references/40-coins-squircle.md) | avec retenue | oui |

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
- Entrées et sorties courtes, depuis le bouton touché (08) ; une attente dit ce qu'elle fait (10).
- Aucune erreur découverte seulement après « Valider » (12), aucun texte perdu (16), une suppression qui s'annule (15).

## Relire avant de publier

- Espaces sur la grille, un ou deux bords gauches par carte (21, 24).
- Une seule famille de gris, des ombres teintées, des dégradés sans cassure (22, 23).
- À 320 px : boutons sur une ligne, rien ne défile de côté, plein écran en `svh` (25).
- Au clavier : contour toujours visible. Sans couleur : l'urgence se lit encore (26).
- Images à la bonne taille, police préchargée, rien qui bouge au chargement (32, 33, 34).
- Titre, description et image de partage écrits pour ce site (27).
- Couleurs de réussite et d'erreur prises dans la palette du projet : garder le sens, ajuster la nuance.
- Plus d'émoji en guise d'icône, de violet dégradé ni de point d'exclamation (28).

Annoncer les écarts trouvés avec l'endroit et la correction, sans tout refaire d'office.
