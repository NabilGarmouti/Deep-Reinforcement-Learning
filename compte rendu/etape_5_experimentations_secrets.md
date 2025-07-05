# Étape 5 : Expérimentations et Comparaisons sur Environnements Secrets et Classiques

## 1. Objectif de l’étape

- Appliquer et comparer l’algorithme Q-learning (et autres algos RL) sur des environnements **secrets** (SecretEnv0, 1, 2, 3) et **ouverts** (Monty Hall, GridWorld, LineWorld, Rock Paper Scissors).
- Analyser la capacité de l’agent à apprendre dans des environnements inconnus et à comparer les résultats avec des environnements de référence.

---

## 2. Ce qui a été fait

### a. **Préparation des notebooks de comparaison**
- Création de notebooks pour chaque environnement secret :  
  - `secret_env0_comparaison.ipynb`
  - `secret_env1_comparaison.ipynb`
  - `secret_env2_comparaison.ipynb`
  - `secret_env3_comparaison.ipynb`
- Remplissage de chaque notebook avec le code Q-learning de base, adapté à chaque environnement.

### b. **Exécution et observation**
- Lancement de l’apprentissage Q-learning sur chaque environnement secret.
- Observation des politiques apprises, des courbes de récompense et des scores moyens.
- Exécution et comparaison sur les environnements ouverts (Monty Hall, GridWorld, LineWorld, Rock Paper Scissors) pour valider le code et servir de référence.

### c. **Problèmes rencontrés**
- **Crash du kernel** ou exécution très longue sur certains environnements secrets (notamment SecretEnv1, 2, 3) lors de l’évaluation de la politique, probablement à cause de boucles infinies ou d’un espace d’états trop grand.
- Ajout d’une **limite de pas par épisode** recommandé pour éviter ces problèmes.
- Difficulté à extraire une politique optimale ou à obtenir une convergence rapide sur certains environnements secrets.

### d. **Premières analyses**
- Sur les environnements ouverts, le Q-learning converge bien et retrouve les politiques attendues (ex : toujours "switch" sur Monty Hall).
- Sur les environnements secrets, la convergence et la politique apprise varient fortement selon l'environnement, ce qui montre la difficulté d'apprentissage sans connaissance de la structure.

---

## 3. Prochaines étapes

- **Corriger les crashs** en ajoutant des limites de pas par épisode dans tous les notebooks.
- **Récupérer et comparer systématiquement** les scores moyens, politiques apprises et courbes de récompense pour chaque environnement.
- **Synthétiser les résultats** dans un tableau comparatif et une analyse globale.
- **Préparer un rapport final** ou des slides pour la soutenance, expliquant la démarche, les difficultés, les résultats et les perspectives.

---

## 4. Conclusion

Cette étape marque le passage à l'expérimentation systématique sur des environnements inconnus, la confrontation aux limites du Q-learning, et la préparation de l'analyse comparative finale qui sera au cœur de la soutenance. 