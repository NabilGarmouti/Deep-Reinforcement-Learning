from rl_envs.monty_hall_level2 import MontyHallLevel2Env
import random

def test_monty_hall_level2():
    env = MontyHallLevel2Env()
    state = env.reset()
    done = False
    total_reward = 0

    print("Initial state:", state)

    while not done:
        actions = env.get_actions(state) if hasattr(env, 'get_actions') else ['A', 'B', 'C', 'D', 'E', 'keep', 'switch']
        if not actions:
            break  # ou continue, selon la logique
        action = random.choice(actions)
        print(f"\n[Step {step + 1}] Agent chooses: {action}")
        state, reward, done, _ = env.step(action)
        total_reward += reward

        # Affichage de l'état après le step
        env.render()

    # Affichage final assuré après le dernier pas
    print(f"\n Final result — Reward: {total_reward}")

if __name__ == "__main__":
    test_monty_hall_level2()
