from rl_envs.grid_world import GridWorldEnv

if __name__ == "__main__":
    # Exemple de grille 4x4 avec un mur et un piège
    walls = [(1, 1), (1, 3), (3, 0), (3, 2)]
    traps = [(1, 3)]
    env = GridWorldEnv(shape=(4, 4), start=(0, 0), goal=(0, 3), walls=walls, traps=traps)
    state = env.reset()
    print("Grille initiale :")
    env.render()

    actions = ['right', 'right', 'down', 'down', 'right', 'up', 'right']
    for i, action in enumerate(actions):
        print(f"\nÉtape {i+1} : action = {action}")
        next_state, reward, done = env.step(action)
        env.render()
        print(f"Nouvel état : {next_state}, Récompense : {reward}, Terminé : {done}")
        if done:
            print("Épisode terminé.")
            break 