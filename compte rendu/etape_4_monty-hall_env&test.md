# 🎲 Monty Hall Environments – Deep Reinforcement Learning

Ce document décrit les deux environnements "Monty Hall" implémentés pour le projet de Deep RL :  
**Monty Hall - Level 1** (standard à 3 portes) et  
**Monty Hall - Level 2** (extension à 5 portes et plusieurs étapes).

---

## 🎯 Objectif général

Le paradoxe de Monty Hall est un problème classique de probabilité décisionnelle. Il permet d’illustrer l’intérêt de **revenir sur un choix initial** lorsque de nouvelles informations apparaissent, ce qui en fait un excellent cas d’étude pour les agents de reinforcement learning.

---

## 🔹 Monty Hall — Level 1

### 🧠 Règles
- 3 portes : A, B, C
- Une seule cache le gain (choisie aléatoirement)
- Étape 1 : l’agent choisit une porte
- Le jeu révèle une porte **perdante non choisie**
- Étape 2 : l’agent décide de :
  - **garder** sa porte ("keep")
  - ou **changer** pour l’autre restante ("switch")
- Le jeu révèle si l’agent a gagné

### 🧱 Caractéristiques techniques
- **Actions** :
  - Étape 1 : `"A"`, `"B"`, `"C"`
  - Étape 2 : `"keep"`, `"switch"`
- **États** :
  - `(porte_choisie, 'step1' ou 'step2')`
- **Reward** :
  - `1.0` si l’agent choisit la bonne porte à la fin
  - `0.0` sinon
- **Épisode terminé** après l’étape 2

### 📂 Fichiers
- Code : `rl_envs/monty_hall_level1.py`
- Test : `tests/test_monty_hall_level1.py`

### ✅ Test vérifie :
- Bonne transition d’étape 1 à 2
- Retrait correct d'une porte perdante
- Bon calcul du reward final
- Affichage des choix de l’agent et de la porte gagnante

---

## 🔸 Monty Hall — Level 2

### 🧠 Règles
- 5 portes : A, B, C, D, E
- Une seule cache le gain
- L’agent prend **4 décisions successives**
- À chaque étape :
  - Le jeu retire une porte perdante non choisie
  - L’agent choisit **la porte à garder**
- Il ne reste que **2 portes** à la fin, mais l’agent n’a plus le choix
- Le jeu révèle le résultat selon **le dernier choix fait**

### 🧱 Caractéristiques techniques
- **Actions** : à chaque étape, une des portes restantes
- **États** : `(liste_des_portes_restantes, numéro_étape)`
- **Reward** : `1.0` si la dernière porte gardée est gagnante, `0.0` sinon
- **Épisode terminé** après 4 décisions

### 📂 Fichiers
- Code : `rl_envs/monty_hall_level2.py`
- Test : `tests/test_monty_hall_level2.py`

### ✅ Test vérifie :
- Réduction du nombre de portes à chaque étape
- Respect des étapes et du nombre de décisions (4)
- Calcul final du reward
- Historique complet des choix

---

## ⚖️ Différences entre Level 1 et Level 2

| Caractéristique         | Level 1             | Level 2                     |
|-------------------------|---------------------|-----------------------------|
| Nombre de portes        | 3                   | 5                           |
| Nombre d'étapes         | 2 (1 choix + 1 switch) | 4 décisions successives   |
| Révélation progressive  | Oui (1 porte)       | Oui (1 porte par étape)     |
| Objectif de l'agent     | Choisir ou switcher | Garder une bonne porte      |
| Difficulté stratégique  | Moyenne             | Plus complexe (plusieurs étapes d’incertitude) |

---

## 📘 Utilité pédagogique

- **Level 1** : introduit la notion de **"switching policy"** (l’intérêt de changer d’avis)
- **Level 2** : permet d’évaluer un agent dans un cadre où les informations sont révélées **progressivement**, simulant une **incertitude séquentielle** plus réaliste

---

## ✅ À faire ensuite

- Implémenter un **agent intelligent** pour explorer la stratégie optimale (toujours switcher ? parfois ?)
- Tester les algorithmes de RL sur ces environnements
