import numpy as np

class PolicyIteration:
    """
    Algorithme Policy Iteration pour un environnement de type GridWorldEnv ou LineWorldEnv.
    """
    def __init__(self, env, gamma=0.9, theta=1e-4):
        self.env = env
        self.gamma = gamma
        self.theta = theta
        if hasattr(env, 'shape'):
            self.V = np.zeros(env.shape)
            self.policy = np.full(env.shape + (1,), '', dtype=object)
            for s in env.get_states():
                if s not in env.terminal_states:
                    self.policy[s][0] = env.get_actions(s)[0]
        else:
            self.V = np.zeros(env.size)
            self.policy = np.array([
                [env.get_actions(s)[0]] if s not in env.terminal_states else ['']
                for s in env.get_states()
            ], dtype=object)

    def policy_evaluation(self):
        """Évalue la politique courante jusqu'à convergence."""
        while True:
            delta = 0
            for s in self.env.get_states():
                if s in self.env.terminal_states:
                    continue
                v = self.V[s] if hasattr(self.env, 'shape') else self.V[s]
                a = self.policy[s][0]
                saved_state = self.env.state
                self.env.state = s
                next_state, reward, done, *_ = self.env.step(a)
                self.env.state = saved_state
                v_next = self.V[next_state] if hasattr(self.env, 'shape') else self.V[next_state]
                if hasattr(self.env, 'shape'):
                    self.V[s] = reward + self.gamma * v_next
                    delta = max(delta, abs(v - self.V[s]))
                else:
                    self.V[s] = reward + self.gamma * v_next
                    delta = max(delta, abs(v - self.V[s]))
            if delta < self.theta:
                break

    def policy_improvement(self):
        """Améliore la politique courante. Retourne True si la politique a changé."""
        policy_stable = True
        for s in self.env.get_states():
            if s in self.env.terminal_states:
                continue
            old_action = self.policy[s][0]
            action_values = []
            for a in self.env.get_actions(s):
                saved_state = self.env.state
                self.env.state = s
                next_state, reward, done, *_ = self.env.step(a)
                self.env.state = saved_state
                v_next = self.V[next_state] if hasattr(self.env, 'shape') else self.V[next_state]
                action_value = reward + self.gamma * v_next
                action_values.append((action_value, a))
            best_value, best_action = max(action_values, key=lambda x: x[0])
            self.policy[s][0] = best_action
            if old_action != best_action:
                policy_stable = False
        return policy_stable

    def run(self):
        """Exécute Policy Iteration jusqu'à convergence de la politique."""
        while True:
            self.policy_evaluation()
            if self.policy_improvement():
                break
        return self.V, self.policy

    def print_results(self):
        print("Valeur des états :")
        print(self.V)
        print("Politique optimale :")
        print(self.policy)

def main():
    print("hello world")