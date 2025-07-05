import random
from rl_envs.base_env import BaseEnv

class MontyHallLevel1Env(BaseEnv):
    def __init__(self):
        self.doors = ['A', 'B', 'C']
        self.reset()

    def reset(self):
        self.winning_door = random.choice(self.doors)
        self.agent_choice = None
        self.remaining_door = None
        self.step_stage = 'step1'
        self.done = False
        return (self.agent_choice, self.step_stage)

    def step(self, action):
        if self.step_stage == 'step1':
            assert action in self.doors, "Invalid door selection."
            self.agent_choice = action
            # Choix d'une porte à révéler
            possible_reveals = [d for d in self.doors if d != self.agent_choice and d != self.winning_door]
            if not possible_reveals:
                possible_reveals = [d for d in self.doors if d != self.agent_choice]
            revealed = random.choice(possible_reveals)
            self.remaining_door = [d for d in self.doors if d != self.agent_choice and d != revealed][0]
            self.step_stage = 'step2'
            return (self.agent_choice, self.step_stage), 0.0, False, {}

        elif self.step_stage == 'step2':
            assert action in ['keep', 'switch'], "Invalid action in step2."
            final_choice = self.agent_choice if action == 'keep' else self.remaining_door
            reward = 1.0 if final_choice == self.winning_door else 0.0
            self.done = True
            return (final_choice, 'done'), reward, self.done, {}

        else:
            raise Exception("Invalid game state")

    def render(self):
        print(f"Stage: {self.step_stage}")
        print(f"Agent chose: {self.agent_choice}")
        if self.step_stage == 'step2':
            print(f"Remaining door: {self.remaining_door}")
        elif self.step_stage == 'done':
            print(f"Winning door was: {self.winning_door}")

    def get_actions(self, state):
        agent_choice, step_stage = state
        if step_stage == 'step1':
            return ['A', 'B', 'C']
        elif step_stage == 'step2':
            return ['keep', 'switch']
        else:
            return []

    def get_states(self):
        states = []
        states.append((None, 'step1'))
        for door in self.doors:
            states.append((door, 'step2'))
            states.append((door, 'done'))
        return states
