# Dossier de comparaisons et analyses

Ce dossier contient :
- Les comparaisons des algorithmes d'apprentissage par renforcement sur différents environnements
- Les études d'impact des hyperparamètres (alpha, gamma, epsilon, nombre d'épisodes, etc.)
- Les résultats (policy, value functions, Q-tables) pour chaque algorithme et environnement
- Les interprétations et recommandations sur le choix des algorithmes selon l'environnement

## Exigences de l'énoncé
- Tester tous les algorithmes sur tous les environnements
- Étudier l'impact des hyperparamètres
- Déterminer quel algorithme est le plus judicieux selon l'environnement
- Présenter les résultats de façon claire (tableaux, graphiques, visualisations)
- Fournir les politiques et fonctions de valeur entraînées
- Proposer une méthodologie de choix d'hyperparamètres
- Interpréter les résultats obtenus

## Organisation
- Un fichier par environnement (ex: `lineworld_comparaison.md`, `gridworld_comparaison.md`)
- Un fichier synthèse globale
- D'autres fichiers pour les graphiques ou notebooks d'analyse 

### Étude d'impact des hyperparamètres sur Q-Learning (LineWorld)

Pour différentes valeurs de `alpha` (0.01, 0.1, 0.5) et `epsilon` (0.01, 0.1, 0.3), la politique apprise est toujours :

{0: [''], 1: ['left'], 2: ['left'], 3: ['left'], 4: ['']}

Cela montre que, sur LineWorld, Q-Learning est très robuste aux choix d'hyperparamètres : la politique optimale est systématiquement trouvée, même avec un faible taux d'apprentissage ou un fort taux d'exploration.  
Cela s'explique par la simplicité de l'environnement et le nombre suffisant d'épisodes d'apprentissage.

**À approfondir** : Sur des environnements plus complexes, l'impact des hyperparamètres sera plus marqué. 