from rl_envs.line_world import LineWorldEnv
from rl_algorithms.value_iteration import ValueIteration

def test_value_iteration():
    env = LineWorldEnv(size=5)
    
    # Afficher l'environnement initial
    print("\nEnvironnement initial:")
    env.render()
    
    # Créer et exécuter l'algorithme
    print("\nDébut de l'itération de valeur...")
    vi = ValueIteration(env, gamma=0.9, theta=1e-4)
    V, policy = vi.run()
    
    # Afficher les résultats
    print("\nValeurs finales:")
    for state in range(len(V)):
        print(f"État {state}: {V[state]:.3f}")
    
    print("\nPolitique finale:")
    print("Policy:", policy)
    print("\nAffichage de la politique sur la ligne :")
    env.render_policy(policy)

if __name__ == "__main__":
    test_value_iteration() 