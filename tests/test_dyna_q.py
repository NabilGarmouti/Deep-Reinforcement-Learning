from rl_envs.grid_world import GridWorldEnv
from rl_algorithms.dyna_q import DynaQ

def test_dyna_q():
    env = GridWorldEnv(shape=(3, 3))
    agent = DynaQ(env, episodes=100, n_planning=5)
    agent.learn()
    policy = agent.extract_policy()
    print("Policy:", policy)
    env.render_policy(policy)

if __name__ == "__main__":
    test_dyna_q() 