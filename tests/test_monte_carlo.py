from rl_envs.line_world import LineWorldEnv
from rl_algorithms.monte_carlo import MonteCarlo

def test_monte_carlo():
    env = LineWorldEnv(size=5)
    agent = MonteCarlo(env, episodes=100)
    
    # Afficher l'environnement initial
    print("\nEnvironnement initial:")
    env.render()
    
    # Entraînement
    print("\nDébut de l'apprentissage Monte Carlo...")
    agent.learn()
    
    # Afficher la Q-table
    print("\nQ-table finale:")
    for (state, action), value in agent.Q.items():
        print(f"État {state}, Action {action}: {value:.3f}")
    
    # Extraire et afficher la politique
    policy = agent.extract_policy()
    print("\nPolitique finale:")
    print("Policy:", policy)
    env.render_policy(policy)

if __name__ == "__main__":
    test_monte_carlo() 