# Étape 1 : Environnement, Policy et Agent (Line World)

## 1. Environnement : Line World

**Qu'est-ce que c'est ?**
- Un environnement simple composé d'une ligne de 5 cases.
- L'agent commence au centre et peut se déplacer à gauche ou à droite.
- S'il atteint l'extrémité gauche, il reçoit une récompense de +1 (victoire).
- S'il atteint l'extrémité droite, il reçoit une récompense de -1 (défaite).
- Sinon, la récompense est 0.

**À quoi ça sert ?**
- L'environnement définit les règles du "jeu" dans lequel l'agent évolue.
- Il permet de tester et de visualiser facilement les algorithmes d'apprentissage par renforcement.

## 2. Policy (Politique)

**Qu'est-ce que c'est ?**
- La policy est la stratégie de l'agent : elle indique, pour chaque état (case), quelle action choisir (gauche ou droite).
- Elle peut être initialisée de façon arbitraire, puis optimisée par des algorithmes comme Value Iteration ou Policy Iteration.

**À quoi ça sert ?**
- La policy guide l'agent pour maximiser sa récompense à long terme.
- Une policy optimale permet à l'agent d'atteindre la meilleure récompense possible dans l'environnement.

## 3. Agent

**Qu'est-ce que c'est ?**
- L'agent est l'entité qui prend des décisions et agit dans l'environnement.
- Il observe l'état courant, consulte la policy, choisit une action, et reçoit une récompense.

**À quoi ça sert ?**
- L'agent est le "joueur" qui apprend à interagir avec l'environnement pour maximiser sa récompense.
- Il permet de tester concrètement l'efficacité de la policy trouvée.

## 4. Ce qui a été fait dans cette étape
- Implémentation de l'environnement Line World (`LineWorldEnv`).
- Implémentation de deux algorithmes de Dynamic Programming : Value Iteration et Policy Iteration.
- Génération de la policy optimale pour Line World.
- Création d'un agent qui suit la policy optimale et atteint la récompense maximale.
- Tests et visualisation du comportement de l'agent étape par étape.

## 5. Conclusion
Cette étape pose les bases de l'apprentissage par renforcement :
- Définir un environnement
- Trouver une stratégie optimale (policy)
- Faire agir un agent selon cette stratégie

C'est un socle essentiel avant de passer à des environnements plus complexes ou à des algorithmes d'apprentissage par l'expérience. 