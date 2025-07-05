from rl_envs.grid_world import GridWorldEnv
from rl_algorithms.q_learning import QLearning

if __name__ == "__main__":
    # Créer l'environnement GridWorld (grille 3x3)
    env = GridWorldEnv(shape=(3, 3))

    # Créer l'agent Q-Learning
    agent = QLearning(env, episodes=100)

    # Entraîner l'agent
    agent.learn()

    # Extraire la politique optimale
    policy = agent.extract_policy()

    # Afficher la politique
    env.render_policy(policy)
