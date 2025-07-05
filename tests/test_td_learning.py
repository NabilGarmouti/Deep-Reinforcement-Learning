from rl_envs.line_world import LineWorldEnv
from rl_algorithms.td_learning import TDLearning

def test_td_learning():
    env = LineWorldEnv(size=5)
    agent = TDLearning(env, episodes=100)
    
    # Afficher l'environnement initial
    print("\nEnvironnement initial:")
    env.render()
    
    # Entraînement
    print("\nDébut de l'apprentissage TD Learning...")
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
    test_td_learning() 