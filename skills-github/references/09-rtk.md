# 09. RTK

**Essayer** : ouvre la réponse pour voir ce que Claude lit à la place.

**Tags** : performance

**Quand** : Claude Code lance beaucoup de commandes (tests, git, journaux) et la limite d'utilisation arrive trop vite.

**Ce qu'il fait** : ce n'est pas un skill mais un petit programme. Il se place entre Claude Code et le terminal et raccourcit le résultat des commandes avant que Claude le lise : seuls les tests en échec, un `git status` en trois lignes. Plus de 100 commandes sont prises en charge ; `rtk gain` affiche ce qui a été économisé.

**Installer** : `brew install rtk`, puis `rtk init -g --agent claude`, et relancer Claude Code. À lancer dans un terminal. Ajouter `--dry-run` à la seconde commande montre les changements sans les faire.

**Retirer** : `rtk init -g --uninstall`, puis `brew uninstall rtk`.

**Dépôt** : [rtk-ai/rtk](https://github.com/rtk-ai/rtk)

**Auteur et licence** : RTK AI Labs, Apache 2.0. Le programme complémentaire `rtk-proxy`, facultatif, a une autre licence (BUSL 1.1). Une version pour entreprises existe à part.

**Origine** : proposé par un membre de la bibliothèque. Dépôt lu le 1er janvier 2027, sans l'installer.

```html demo
<div class="conv"><p class="conv__toi">Lance les tests</p><details><summary>Exemple de ce que Claude lit</summary><ul><li>281 tests, 3 échecs</li><li>Le nom et la cause des 3 échecs</li><li>Les 278 réussites : une ligne</li></ul></details></div>
```

**Pièges** : « jusqu'à 90 % » concerne le résultat des commandes, pas la facture : l'auteur précise que l'économie totale est plus faible. Il modifie les réglages de Claude Code pour tout l'ordinateur (`~/.claude/settings.json`, copie de secours créée). Des utilisateurs signalent des lignes abîmées sur Mac, des sous-agents non pris en compte et, en mode auto, une vérification de plus par commande modifiée : tester d'abord sur un projet sans enjeu, et passer par `rtk bypass` si un résultat semble faux. Un autre programme porte le même nom : `rtk gain` doit afficher un tableau. Refuser les statistiques d'usage et `rtk-proxy` si on n'en a pas besoin.
