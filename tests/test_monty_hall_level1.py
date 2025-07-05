from rl_envs.monty_hall_level1 import MontyHallLevel1Env
import random

def test_monty_hall_level1():
    env = MontyHallLevel1Env()
    state = env.reset()
    done = False

    print("Initial state:", state)

    # Étape 1 : choisir une porte
    first_action = random.choice(['A', 'B', 'C'])
    print(f"Agent chooses door: {first_action}")
    state, reward, done, _ = env.step(first_action)
    env.render()

    # Étape 2 : décider de garder ou changer
    second_action = random.choice(['keep', 'switch'])
    print(f"Agent decides to: {second_action}")
    state, reward, done, _ = env.step(second_action)
    env.render()

    print(f"Final state: {state}, Reward: {reward}, Done: {done}")

if __name__ == "__main__":
    test_monty_hall_level1()
