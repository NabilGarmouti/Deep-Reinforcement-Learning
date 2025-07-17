import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np

class GridWorldEnv:
    """
    Environnement Grid World :
    - Grille 2D (par défaut 4x4)
    - L'agent peut se déplacer dans 4 directions (haut, bas, gauche, droite)
    - Certaines cases peuvent être des murs (infranchissables)
    - Certaines cases sont terminales (récompense positive ou négative)
    """
    def __init__(self, shape=(4, 4), start=(0, 0), goal=(0, 3), walls=None, traps=None):
        self.shape = shape
        self.start = start
        self.goal = goal
        self.state = start
        self.n_states = shape[0] * shape[1]
        self.actions = ['up', 'down', 'left', 'right']
        self.walls = walls if walls else []  # Liste de tuples (x, y)
        self.traps = traps if traps else []  # Liste de tuples (x, y)
        self.terminal_states = [goal] + self.traps

    def reset(self):
        self.state = self.start
        return self.state

    def step(self, action):
        if self.state in self.terminal_states:
            return self.state, 0, True, {}
        x, y = self.state
        if action == 'up':
            nx, ny = x - 1, y
        elif action == 'down':
            nx, ny = x + 1, y
        elif action == 'left':
            nx, ny = x, y - 1
        elif action == 'right':
            nx, ny = x, y + 1
        else:
            raise ValueError(f"Action invalide : {action}")
        # Vérifie les bords et les murs
        if (0 <= nx < self.shape[0] and 0 <= ny < self.shape[1] and (nx, ny) not in self.walls):
            self.state = (nx, ny)
        # Récompense
        if self.state == self.goal:
            return self.state, 1, True, {}
        elif self.state in self.traps:
            return self.state, -1, True, {}
        else:
            return self.state, 0, False, {}

    def get_states(self):
        """Retourne la liste de tous les états valides (hors murs)."""
        states = []
        for i in range(self.shape[0]):
            for j in range(self.shape[1]):
                if (i, j) not in self.walls:
                    states.append((i, j))
        return states

    def get_actions(self, state):
        if state in self.terminal_states:
            return []
        return self.actions

    def render(self):
        """Affiche la grille avec la position de l'agent, les murs, le but et les pièges."""
        grid = [['.' for _ in range(self.shape[1])] for _ in range(self.shape[0])]
        for (i, j) in self.walls:
            grid[i][j] = 'X'
        for (i, j) in self.traps:
            grid[i][j] = 'T'
        gi, gj = self.goal
        grid[gi][gj] = 'G'
        si, sj = self.state
        if grid[si][sj] == '.':
            grid[si][sj] = 'A'
        print('\n'.join(' '.join(row) for row in grid))

    def render_policy(self, policy):
        """Affiche la politique sous forme de flèches sur la grille."""
        arrow = {'up': '↑', 'down': '↓', 'left': '←', 'right': '→', '': ' '}
        grid = [['' for _ in range(self.shape[1])] for _ in range(self.shape[0])]
        for i in range(self.shape[0]):
            for j in range(self.shape[1]):
                if (i, j) in self.walls:
                    grid[i][j] = 'X'
                elif (i, j) == self.goal:
                    grid[i][j] = 'G'
                elif (i, j) in self.traps:
                    grid[i][j] = 'T'
                else:
                    a = policy[i, j][0] if policy[i, j][0] else ''
                    grid[i][j] = arrow.get(a, '.')
        print('\n'.join(' '.join(row) for row in grid))

