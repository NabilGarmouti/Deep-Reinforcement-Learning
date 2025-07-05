from rl_envs.line_world import LineWorldEnv

if __name__ == "__main__":
    env = LineWorldEnv(size=5)
    state = env.reset()
    print("État initial :")
    env.render()

    actions = ['left', 'left', 'right', 'right', 'right']
    for i, action in enumerate(actions):
        print(f"\nÉtape {i+1} : action = {action}")
        next_state, reward, done = env.step(action)
        env.render()
        print(f"Nouvel état : {next_state}, Récompense : {reward}, Terminé : {done}")
        if done:
            print("Épisode terminé.")
            break 