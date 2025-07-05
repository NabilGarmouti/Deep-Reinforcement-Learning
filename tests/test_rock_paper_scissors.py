from rl_envs.rock_paper_scissors import RockPaperScissorsEnv
import random

def test_rps_env():
    env = RockPaperScissorsEnv()
    state = env.reset()
    done = False
    total_reward = 0

    print("Initial State:", state)

    while not done:
        action = random.choice(env.ACTIONS)
        print(f"Agent plays: {action}")
        state, reward, done, _ = env.step(action)
        print(f"New State: {state}, Reward: {reward}, Done: {done}")
        env.render()
        total_reward += reward

    print("Total reward over 2 rounds:", total_reward)

if __name__ == "__main__":
    test_rps_env()
