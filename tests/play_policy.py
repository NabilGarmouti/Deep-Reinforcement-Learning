from rl_envs.line_world import LineWorldEnv
from rl_algorithms.policy_iteration import PolicyIteration

if __name__ == "__main__":
    env = LineWorldEnv(size=5)
    # On utilise Policy Iteration pour obtenir la politique optimale
    pi = PolicyIteration(env, gamma=0.9, theta=1e-4)
    _, policy = pi.run()

    state = env.reset()
    done = False
    step = 0
    print("État initial :")
    env.render()

    while not done:
        action = policy[state][0]
        print(f"Étape {step+1} : action choisie = {action}")
        next_state, reward, done = env.step(action)
        env.render()
        print(f"Nouvel état : {next_state}, Récompense : {reward}, Terminé : {done}\n")
        state = next_state
        step += 1
    print("Épisode terminé.") 