import random
from rl_envs.base_env import BaseEnv

class RockPaperScissorsEnv(BaseEnv):
    ACTIONS = ["rock", "paper", "scissors"]

    def __init__(self):
        self.reset()

    def reset(self):
        self.round = 1
        self.agent_first_action = None
        self.done = False
        return self._get_state()

    def get_states(self):
        # Liste exhaustive des états possibles
        states = [(1, None)]
        for action in self.ACTIONS:
            states.append((2, action))  # Après le 1er round
            states.append((3, action))  # État terminal après le 2ᵉ round
        return states

    def step(self, action):
        assert action in self.ACTIONS, "Invalid action"

        reward = 0
        if self.round == 1:
            self.agent_first_action = action
            opponent_action = random.choice(self.ACTIONS)
        elif self.round == 2:
            opponent_action = self.agent_first_action
        else:
            raise Exception("Invalid round")

        # Determine reward
        if action == opponent_action:
            reward = 0
        elif (action == "rock" and opponent_action == "scissors") or              (action == "paper" and opponent_action == "rock") or              (action == "scissors" and opponent_action == "paper"):
            reward = 1
        else:
            reward = -1

        # Préparer le passage au round suivant ou terminer la partie
        self.round += 1
        self.done = self.round > 2

        return self._get_state(), reward, self.done, {}

    def render(self):
        print(f"Round: {self.round - 1}")
        print(f"Agent's choice: {self.agent_first_action if self.round > 1 else '???'}")

    def get_actions(self, state):
        """Retourne la liste des actions possibles pour l'état donné.
        Pour les rounds 1 et 2, toutes les actions sont possibles.
        Au round 3 (état terminal), aucune action n'est disponible.
        """
        round_num, _ = state
        return self.ACTIONS if round_num <= 2 else []

    # --- Internal helpers -------------------------------------------------
    def _get_state(self):
        """Représente l'état sous la forme attendue par les algorithmes :
        (round, première_action_de_l_agent).
        round ∈ {1,2,3} (3 juste après le second coup, état terminal).
        """
        return (self.round, self.agent_first_action)

