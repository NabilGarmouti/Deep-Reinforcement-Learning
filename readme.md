# Projet Deep Reinforcement Learning

Ce projet implémente et compare différents algorithmes d'apprentissage par renforcement sur plusieurs environnements.

## 🎯 Objectifs

- Développer une bibliothèque d'algorithmes d'apprentissage par renforcement
- Créer plusieurs environnements de test 
- Comparer les performances des algorithmes
- Analyser l'impact des hyperparamètres
- Tester sur des environnements "mystères"

## 🔧 Algorithmes Implémentés

### Programmation Dynamique
- **Policy Iteration** : Itération sur les politiques
- **Value Iteration** : Itération sur les valeurs

### Méthodes Monte Carlo
- **Monte Carlo ES** : Exploring Starts
- **Monte Carlo On-Policy** : Contrôle on-policy first visit
- **Monte Carlo Off-Policy** : Contrôle off-policy avec importance sampling

### Temporal Difference Learning
- **SARSA** : State-Action-Reward-State-Action
- **Q-Learning** : Apprentissage hors-politique
- **TD Learning** : Apprentissage par différence temporelle

### Planning
- **Dyna-Q** : Apprentissage avec modélisation

## 🌍 Environnements

### Environnements de Base
- **Line World** : Ligne de n cases avec récompenses aux extrémités
- **Grid World** : Grille 2D avec obstacles et objectifs
- **Rock Paper Scissors** : Pierre-Feuille-Ciseaux sur 2 rounds avec stratégie spéciale
- **Monty Hall Level 1** : Paradoxe de Monty Hall classique (3 portes)
- **Monty Hall Level 2** : Version étendue avec 5 portes et 4 actions

### Environnements Secrets
- **Secret Env 0-3** : Environnements mystères pour tester l'adaptabilité

## 📊 Comparaisons et Analyses

Le dossier `comparaisons/` contient des notebooks Jupyter qui :
- Comparent tous les algorithmes sur chaque environnement
- Analysent l'impact des hyperparamètres (α, γ, ε, nombre d'épisodes)
- Visualisent la convergence avec des graphiques
- Évaluent les politiques apprises

## 🚀 Installation et Utilisation

### Prérequis
```bash
pip install -r requirements.txt
```

### Structure du Projet
```
Deep_Reinforcement/
├── rl_algorithms/          # Algorithmes d'apprentissage
├── rl_envs/               # Environnements de test
├── rl_utils/              # Utilitaires (métriques, visualisation)
├── comparaisons/          # Notebooks de comparaison
├── tests/                 # Tests unitaires
└── saved_models/          # Modèles sauvegardés
```

### Exécution des Tests
```bash
pytest
```

### Exécution des Notebooks
```bash
jupyter notebook comparaisons/
```

## 📈 Résultats

Chaque algorithme est évalué selon :
- **Temps de convergence** : Nombre d'épisodes pour atteindre une politique stable
- **Qualité de la politique** : Performance de la politique finale
- **Robustesse** : Stabilité avec différents hyperparamètres
- **Adaptabilité** : Performance sur les environnements secrets

## 🔬 Méthodologie

1. **Implémentation** : Chaque algorithme suit l'interface commune `BaseAgent`
2. **Validation** : Tests unitaires pour chaque composant
3. **Benchmarking** : Comparaison systématique sur tous les environnements
4. **Analyse** : Étude statistique des résultats avec visualisations

## 📝 Documentation

- `compte rendu/` : Documentation détaillée de chaque étape
- `tests/` : Exemples d'utilisation de chaque algorithme
- `comparaisons/` : Analyses complètes avec graphiques


