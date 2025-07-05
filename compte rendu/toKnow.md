# 🧠 Étape 1 — Compréhension des familles d’algorithmes de Reinforcement Learning

---

## 🎯 Objectif de cette étape

Avant d’entraîner un agent, il faut comprendre **les grandes familles d’algorithmes** du Reinforcement Learning, savoir :

- Ce qu’ils font
- Comment ils fonctionnent
- Quand les utiliser
- Leur lien entre eux

---

## 🔹 1. Programmation Dynamique (DP)

### 🧩 C’est quoi ?
Des méthodes **tabulaires** qui nécessitent une connaissance **complète** de l’environnement (modèle de transition connu).

### 🛠️ Exemples :
- **Value Iteration** : mise à jour répétée des valeurs d’état.
- **Policy Iteration** : alternance entre évaluation de la policy et amélioration.

### 📌 Quand l’utiliser ?
- Quand tu **connais parfaitement** l’environnement (fonction de transition T(s, a, s')).
- Pour vérifier théoriquement une politique optimale (comme sur GridWorld).

### 🧠 À retenir :
- C’est une base pour comprendre les autres méthodes.
- Nécessite un modèle = **pas réaliste pour le monde réel**.

---

## 🔸 2. Monte Carlo (MC)

### 🧩 C’est quoi ?
Des méthodes **sans modèle**, qui utilisent des **épisodes complets** pour estimer les valeurs d’actions ou d’états par **moyenne**.

### 🛠️ Exemples :
- **MC-ES (Exploring Starts)** : apprend une politique optimale.
- **On-policy First Visit** : estime les Q-values avec exploration.
- **Off-policy (avec importance sampling)** : sépare comportement et target policy.

### 📌 Quand l’utiliser ?
- Quand tu ne connais pas l’environnement mais peux **jouer des épisodes entiers**.
- Quand l’environnement est **épisodique**.

### 🧠 À retenir :
- Pas besoin de modèle
- Estimation après **chaque épisode**
- Moins adapté à des environnements à long horizon sans fin

---

## 🔶 3. Temporal Difference Learning (TD)

### 🧩 C’est quoi ?
Des méthodes **sans modèle** et **incrémentales** : elles mettent à jour la valeur d’un état **avant la fin de l’épisode**, en se basant sur le prochain état.

### 🛠️ Exemples :
- **SARSA** (on-policy)
- **Q-Learning** (off-policy)
- **Expected SARSA** (moyenne pondérée des actions futures)

### 📌 Quand l’utiliser ?
- Quand tu ne connais pas l’environnement
- Quand tu veux apprendre **au fil du temps** sans attendre la fin

### 🧠 À retenir :
- Méthode **la plus utilisée** dans le monde réel
- Convergence prouvée si bien paramétré
- Nécessite exploration (ε-greedy)

---

## 🧠 4. Planning (Dyna-Q)

### 🧩 C’est quoi ?
Un **hybride** entre model-free et model-based :
- L’agent apprend un modèle en ligne
- Et utilise ce modèle pour simuler et améliorer plus vite

### 🛠️ Exemple :
- **Dyna-Q** : combine Q-learning + replay de transitions simulées
- **Dyna-Q+** : bonus pour explorer des actions peu visitées

### 📌 Quand l’utiliser ?
- Si tu peux **construire un modèle en apprenant**
- Si tu veux **accélérer l’apprentissage** par de la simulation interne

### 🧠 À retenir :
- Très efficace quand tu peux **exploiter les deux mondes** (réel + simulé)

---

## 🧾 Comment se souvenir de l’implémentation ?

### 🎓 Mémo visuel par famille

| Famille   | Clé         | Mise à jour                      | Besoin d’épisodes ? | Connaissance du modèle ? |
|-----------|-------------|----------------------------------|----------------------|---------------------------|
| DP        | 💾 modèle    | V(s) = max_a Σ P(s',r) [r + γV(s')] | ❌                  | ✅ Oui                    |
| MC        | 🧮 moyenne   | Moyenne des returns               | ✅ Oui               | ❌ Non                   |
| TD        | 🔁 bootstrap | V(s) = V(s) + α[r + γV(s') - V(s)] | ❌                  | ❌ Non                   |
| Planning  | 🧠 + 💾      | Mélange TD + modèle simulé        | ❌                  | Partiellement             |

---

