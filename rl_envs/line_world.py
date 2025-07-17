from rl_envs.base_env import BaseEnv

class LineWorldEnv:
    """
    Environnement Line World :
    - Une ligne de n cases (par défaut 5)
    - L'agent commence au centre
    - Actions possibles : 'left' ou 'right'
    - Récompense +1 à l'extrémité gauche, -1 à l'extrémité droite, 0 sinon
    """
    def __init__(self, size=5):
        assert size >= 3, "La taille doit être au moins 3."
        self.size = size
        self.start_state = size // 2  # Position de départ (milieu)
        self.state = self.start_state
        self.terminal_states = [0, size - 1]
        self.actions = ['left', 'right']

    def reset(self):
        """Remet l'agent au point de départ et retourne l'état initial."""
        self.state = self.start_state
        return self.state

    def step(self, action):
        """
        Applique l'action ('left' ou 'right'), met à jour l'état, retourne :
        - nouvel état
        - récompense
        - booléen indiquant si l'état est terminal
        """
        if action not in self.actions:
            raise ValueError(f"Action invalide : {action}")
        if self.state in self.terminal_states:
            return self.state, 0, True, {}  # Déjà terminé
        if action == 'left':
            self.state = max(0, self.state - 1)
        else:
            self.state = min(self.size - 1, self.state + 1)
        # Récompense
        if self.state == 0:
            return self.state, 1, True, {}
        elif self.state == self.size - 1:
            return self.state, -1, True, {}
        else:
            return self.state, 0, False, {}

    def render(self):
        """Affiche la ligne avec la position de l'agent."""
        line = ['.'] * self.size
        line[self.state] = 'A'  # A pour Agent
        print(' '.join(line))

    def get_states(self):
        return list(range(self.size))

    def get_actions(self, state):
        if state in self.terminal_states:
            return []
        return ["left", "right"]

    def render_policy(self, policy):
        display = ""
        for s in range(self.size):
            if s == 0:
                display += "[+1] "
            elif s == self.size - 1:
                display += "[-1] "
            else:
                display += f"[{policy[s][0]}] "
        print(display)
