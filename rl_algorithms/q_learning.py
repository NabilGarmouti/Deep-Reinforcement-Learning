import numpy as np
import random

class QLearning:
    """
    Algorithme Q-Learning générique pour LineWorldEnv et GridWorldEnv.
    """
    def __init__(self, env, alpha=0.1, gamma=0.9, epsilon=0.1, episodes=500, 
                 epsilon_decay=0.995, epsilon_min=0.01):
        self.env = env
        self.alpha = alpha      # Taux d'apprentissage
        self.gamma = gamma      # Facteur de discount
        self.epsilon = epsilon  # Taux d'exploration initial
        self.epsilon_start = epsilon  # Sauvegarde epsilon initial
        self.epsilon_decay = epsilon_decay  # Facteur de décroissance
        self.epsilon_min = epsilon_min      # Epsilon minimum
        self.episodes = episodes
        # Q-table : dictionnaire {(état, action): valeur}
        self.Q = {}
        # Pour GridWorld, on a des états tuple, pour LineWorld des int

    def get_Q(self, state, action):
        return self.Q.get((state, action), 0.0)

    def choose_action(self, state):
        actions = self.env.get_actions(state)
        if not actions:
            return None
        # ε-greedy
        if random.random() < self.epsilon:
            return random.choice(actions)
        qs = [self.get_Q(state, a) for a in actions]
        max_q = max(qs)
        # En cas d'égalité, choisir aléatoirement parmi les meilleures
        best_actions = [a for a, q in zip(actions, qs) if q == max_q]
        return random.choice(best_actions)

    def learn(self):
        """Apprend la fonction Q et renvoie la récompense cumulée par épisode
        pour un affichage de convergence. Inclut epsilon decay.
        """
        rewards_history = []

        for ep in range(self.episodes):
            state = self.env.reset()
            done = False
            total_reward = 0
            steps = 0
            max_steps = 1000  # Limite de pas par épisode pour éviter les boucles infinies

            while not done and steps < max_steps:
                steps += 1
                action = self.choose_action(state)
                if action is None:
                    break

                next_state, reward, done, *_ = self.env.step(action)

                total_reward += reward  # cumul des récompenses pour l'épisode

                # Mise à jour Q-learning
                next_actions = self.env.get_actions(next_state)
                max_next_q = max([self.get_Q(next_state, a) for a in next_actions], default=0.0)
                old_q = self.get_Q(state, action)
                self.Q[(state, action)] = old_q + self.alpha * (reward + self.gamma * max_next_q - old_q)

                state = next_state

            rewards_history.append(total_reward)
            
            # 🔄 EPSILON DECAY - Diminue epsilon après chaque épisode
            if self.epsilon > self.epsilon_min:
                self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)

        return rewards_history

    def extract_policy(self):
        # Pour chaque état, choisir l'action avec la plus grande Q-value
        policy = {}
        for state in self.env.get_states():
            actions = self.env.get_actions(state)
            if not actions:
                policy[state] = ['']
                continue
            qs = [self.get_Q(state, a) for a in actions]
            max_q = max(qs)
            best_actions = [a for a, q in zip(actions, qs) if q == max_q]
            policy[state] = [random.choice(best_actions)]
        return policy

    def get_policy_array(self):
        # Pour affichage avec render_policy (LineWorld: array 1D, GridWorld: array 2D)
        if hasattr(self.env, 'shape'):
            arr = np.full(self.env.shape + (1,), '', dtype=object)
            policy = self.extract_policy()
            for s, a in policy.items():
                arr[s][0] = a[0]
            return arr
        else:
            arr = np.full((self.env.size, 1), '', dtype=object)
            policy = self.extract_policy()
            for s, a in policy.items():
                arr[s][0] = a[0]
            return arr 