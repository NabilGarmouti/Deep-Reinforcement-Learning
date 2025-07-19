import numpy as np
import random

class MonteCarloOffPolicy:
    """
    Off-policy Monte Carlo Control avec importance sampling.
    """
    def __init__(self, env, gamma=0.9, epsilon=0.1, episodes=500,
                 epsilon_decay=0.995, epsilon_min=0.01):
        self.env = env
        self.gamma = gamma      # Facteur de discount
        self.epsilon = epsilon  # Pour la politique comportementale (exploration initial)
        self.epsilon_start = epsilon  # Sauvegarde epsilon initial
        self.epsilon_decay = epsilon_decay  # Facteur de décroissance
        self.epsilon_min = epsilon_min      # Epsilon minimum
        self.episodes = episodes
        # Q-table : dictionnaire {(état, action): valeur}
        self.Q = {}
        # Cumulative weights pour chaque (état, action)
        self.C = {}
        # Politique cible (greedy sur Q)
        self.target_policy = {}

    def get_Q(self, state, action):
        return self.Q.get((state, action), 0.0)

    def behavior_policy(self, state):
        actions = self.env.get_actions(state)
        if not actions:
            return None
        # ε-greedy
        if random.random() < self.epsilon:
            return random.choice(actions)
        qs = [self.get_Q(state, a) for a in actions]
        max_q = max(qs)
        best_actions = [a for a, q in zip(actions, qs) if q == max_q]
        return random.choice(best_actions)

    def greedy_action(self, state):
        actions = self.env.get_actions(state)
        if not actions:
            return None
        qs = [self.get_Q(state, a) for a in actions]
        max_q = max(qs)
        best_actions = [a for a, q in zip(actions, qs) if q == max_q]
        return random.choice(best_actions)

    def learn(self):
        """Apprend la fonction Q et renvoie la récompense cumulée par épisode
        pour un affichage de convergence.
        """
        rewards_history = []
        
        for ep in range(self.episodes):
            state = self.env.reset()
            done = False
            episode = []
            steps = 0
            max_steps = 1000  # Limite de pas par épisode pour éviter les boucles infinies
            total_reward = 0
            
            while not done and steps < max_steps:
                steps += 1
                action = self.behavior_policy(state)
                if action is None:
                    break
                next_state, reward, done, *_ = self.env.step(action)
                episode.append((state, action, reward))
                total_reward += reward
                state = next_state
                
            G = 0
            W = 1
            for t in reversed(range(len(episode))):
                state, action, reward = episode[t]
                G = self.gamma * G + reward
                self.C[(state, action)] = self.C.get((state, action), 0.0) + W
                old_q = self.get_Q(state, action)
                self.Q[(state, action)] = old_q + (W / self.C[(state, action)]) * (G - old_q)
                # Politique cible : greedy sur Q
                greedy_a = self.greedy_action(state)
                if action != greedy_a:
                    break
                actions = self.env.get_actions(state)
                if not actions:
                    break
                # Probabilité d'action sous la politique comportementale (ε-greedy)
                n = len(actions)
                prob = self.epsilon / n + (1 - self.epsilon) if action == greedy_a else self.epsilon / n
                W = W / prob if prob > 0 else 0
                if W == 0:
                    break
                    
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