import numpy as np

class ValueIteration:
    """
    Algorithme Value Iteration pour un environnement de type GridWorldEnv ou LineWorldEnv.
    """
    def __init__(self, env, gamma=0.9, theta=1e-4):
        self.env = env
        self.gamma = gamma
        self.theta = theta
        # Pour GridWorld, on utilise un tableau 2D pour V et policy
        if hasattr(env, 'shape'):
            self.V = np.zeros(env.shape)
            self.policy = np.full(env.shape + (1,), '', dtype=object)
        else:
            self.V = np.zeros(env.size)
            self.policy = np.full((env.size, 1), '', dtype=object)

    def run(self):
        """Exécute Value Iteration jusqu'à convergence."""
        while True:
            delta = 0
            for s in self.env.get_states():
                if s in self.env.terminal_states:
                    continue  # Pas besoin de mettre à jour les états terminaux
                v = self.V[s] if hasattr(self.env, 'shape') else self.V[s]
                action_values = []
                for a in self.env.get_actions(s):
                    # Simuler l'action depuis l'état s
                    saved_state = self.env.state
                    self.env.state = s
                    next_state, reward, done, *_ = self.env.step(a)
                    self.env.state = saved_state  # Restaure l'état
                    v_next = self.V[next_state] if hasattr(self.env, 'shape') else self.V[next_state]
                    action_value = reward + self.gamma * v_next
                    action_values.append((action_value, a))
                # Prend la meilleure action
                best_value, best_action = max(action_values, key=lambda x: x[0])
                if hasattr(self.env, 'shape'):
                    self.V[s] = best_value
                    self.policy[s][0] = best_action
                    delta = max(delta, abs(v - self.V[s]))
                else:
                    self.V[s] = best_value
                    self.policy[s][0] = best_action
                    delta = max(delta, abs(v - self.V[s]))
            if delta < self.theta:
                break
        return self.V, self.policy

    def print_results(self):
        print("Valeur des états :")
        print(self.V)
        print("Politique optimale :")
        print(self.policy)
