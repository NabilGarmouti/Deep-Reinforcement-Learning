# Étape 2 : Environnement Grid World

## 1. Environnement : Grid World

**Qu'est-ce que c'est ?**
- Un environnement sous forme de grille 2D (par exemple 4x4 cases).
- L'agent commence dans une case de départ et peut se déplacer dans 4 directions : haut, bas, gauche, droite.
- Certaines cases peuvent être des murs (infranchissables), d'autres des pièges (récompense négative), et une ou plusieurs cases sont des buts (récompense positive).
- L'agent reçoit une récompense selon la case atteinte :
  - +1 pour le but
  - -1 pour un piège
  - 0 pour les autres cases

**À quoi ça sert ?**
- Grid World est un environnement classique pour tester et comparer des algorithmes d'apprentissage par renforcement.
- Il permet de visualiser des politiques plus complexes que dans Line World.
- Il sert de base pour expérimenter des stratégies d'exploration, d'évitement d'obstacles, et d'optimisation de chemin.

## 2. Ce qui a été fait dans cette étape
- Implémentation de la classe `GridWorldEnv` dans `rl_envs/grid_world.py`.
- Gestion des déplacements, des murs, des pièges, du but, et des récompenses.
- Méthodes d'affichage de la grille et de la politique (sous forme de flèches).
- Création d'un script de test (`test_grid_world.py`) qui fait jouer l'agent automatiquement selon une séquence d'actions prédéfinies.
- Vérification du bon fonctionnement de l'environnement (déplacements, gestion des murs, des pièges, des états terminaux, affichage).

## 3. Pourquoi cette étape est importante
- Elle permet de valider la robustesse de l'environnement avant d'y appliquer des algorithmes d'apprentissage.
- Elle prépare le terrain pour tester Value Iteration, Policy Iteration, Q-Learning, etc. sur un environnement plus riche.
- Elle offre une visualisation claire des politiques et des trajectoires d'agents.

## 4. Limite rencontrée
- **Le test `test_grid_world_dp.py` (Value Iteration & Policy Iteration sur GridWorld) n'a pas pu être exécuté à cause d'un problème d'import Python (`ModuleNotFoundError: No module named 'rl_envs'`).**
- **Il faudra revenir sur ce point plus tard pour garantir la reproductibilité des résultats sur Grid World.**

## 5. Conclusion
Cette étape marque le passage à des environnements plus complexes et réalistes. Grid World est un excellent terrain d'expérimentation pour comprendre et comparer les performances des différents algorithmes d'apprentissage par renforcement.

La prochaine étape consistera à explorer un nouvel aspect de l'apprentissage par renforcement (nouvel algorithme, nouvel environnement, etc.). 