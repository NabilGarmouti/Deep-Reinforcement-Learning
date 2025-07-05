from rl_envs.grid_world import GridWorldEnv
from rl_algorithms.value_iteration import ValueIteration
from rl_algorithms.policy_iteration import PolicyIteration

if __name__ == "__main__":
    walls = [(1, 1), (1, 3), (3, 0), (3, 2)]
    traps = [(1, 3)]
    env = GridWorldEnv(shape=(4, 4), start=(0, 0), goal=(0, 3), walls=walls, traps=traps)

    print("=== Value Iteration sur Grid World ===")
    vi = ValueIteration(env, gamma=0.9, theta=1e-4)
    V_vi, policy_vi = vi.run()
    vi.print_results()
    print("\nPolitique optimale (Value Iteration) :")
    env.render_policy(policy_vi)

    print("\n=== Policy Iteration sur Grid World ===")
    env.reset()
    pi = PolicyIteration(env, gamma=0.9, theta=1e-4)
    V_pi, policy_pi = pi.run()
    pi.print_results()
    print("\nPolitique optimale (Policy Iteration) :")
    env.render_policy(policy_pi) 