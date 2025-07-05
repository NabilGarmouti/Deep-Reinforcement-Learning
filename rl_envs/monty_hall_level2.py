import random
from rl_envs.base_env import BaseEnv
from itertools import combinations

class MontyHallLevel2Env(BaseEnv):
    def __init__(self):
        self.all_doors = ['A', 'B', 'C', 'D', 'E']
        self.reset()

    def reset(self):
        self.winning_door = random.choice(self.all_doors)
        self.remaining_doors = self.all_doors[:]
        self.agent_choices = []
        self.step_count = 0
        self.done = False
        return (tuple(self.remaining_doors), self.step_count)

    def step(self, action):
        assert action in self.remaining_doors, f"Invalid action: {action}"

        self.agent_choices.append(action)
        self.step_count += 1

        # Retirer une porte perdante non choisie
        removable = [d for d in self.remaining_doors if d != action and d != self.winning_door]
        if not removable:
            removable = [d for d in self.remaining_doors if d != action]
        if removable:
            to_remove = random.choice(removable)
            self.remaining_doors.remove(to_remove)

        if self.step_count >= 4:
            self.done = True
            final_choice = action
            reward = 1.0 if final_choice == self.winning_door else 0.0
            return (tuple(self.remaining_doors), self.step_count), reward, self.done, {}

        print("State:", (tuple(self.remaining_doors), self.step_count), "Action:", action)
        return (tuple(self.remaining_doors), self.step_count), 0.0, self.done, {}

    def render(self):
        print(f"Step: {self.step_count}")
        print(f"Remaining doors: {self.remaining_doors}")
        print(f"Agent history: {self.agent_choices}")
        if self.done:
            print(f"Winning door was: {self.winning_door}")

    def get_actions(self, state):
        remaining_doors, step = state
        # Après 4 choix (step >=4), la partie est terminée
        if step >= 4:
            return []
        return list(remaining_doors)

    def get_states(self):
        states = []
        for step in range(0, 5):
            n_doors = 5 - step
            for doors in combinations(self.all_doors, n_doors):
                states.append((tuple(doors), step))
        return states
