#!/usr/bin/env python3
"""
Module pour permettre le contrôle manuel (agent humain) des environnements RL.
Supporte tous les environnements du projet : GridWorld, LineWorld, Monty Hall, RPS, Secret Envs.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def play_human_gridworld(env):
    """Mode agent humain pour GridWorld."""
    print("=== MODE AGENT HUMAIN - GRIDWORLD ===")
    print("Actions disponibles : up, down, left, right")
    print("Tapez 'quit' pour arrêter")
    
    state = env.reset()
    total_reward = 0
    steps = 0
    
    while True:
        print(f"\n--- Étape {steps + 1} ---")
        env.render()
        print(f"Position actuelle : {state}")
        print(f"Récompense totale : {total_reward}")
        
        actions = env.get_actions(state)
        if not actions:
            print("🎯 Jeu terminé ! Aucune action disponible.")
            break
            
        print(f"Actions possibles : {actions}")
        
        while True:
            try:
                action = input("Votre action : ").strip().lower()
                if action == 'quit':
                    print("🚪 Jeu quitté par l'utilisateur.")
                    return total_reward, steps
                if action in actions:
                    break
                else:
                    print(f"❌ Action invalide. Choisissez parmi : {actions}")
            except (KeyboardInterrupt, EOFError):
                print("\n🚪 Jeu interrompu.")
                return total_reward, steps
        
        state, reward, done, *_ = env.step(action)
        total_reward += reward
        steps += 1
        
        print(f"➡️  Récompense reçue : {reward}")
        
        if done:
            print("\n🎯 Jeu terminé !")
            env.render()
            break
    
    print(f"📊 Score final : {total_reward} en {steps} étapes")
    return total_reward, steps

def play_human_lineworld(env):
    """Mode agent humain pour LineWorld."""
    print("=== MODE AGENT HUMAIN - LINEWORLD ===")
    print("Actions disponibles : left, right")
    print("Tapez 'quit' pour arrêter")
    
    state = env.reset()
    total_reward = 0
    steps = 0
    
    while True:
        print(f"\n--- Étape {steps + 1} ---")
        env.render()
        print(f"Position actuelle : {state}")
        print(f"Récompense totale : {total_reward}")
        
        actions = env.get_actions(state)
        if not actions:
            print("🎯 Jeu terminé ! Aucune action disponible.")
            break
            
        print(f"Actions possibles : {actions}")
        
        while True:
            try:
                action = input("Votre action : ").strip().lower()
                if action == 'quit':
                    print("🚪 Jeu quitté par l'utilisateur.")
                    return total_reward, steps
                if action in actions:
                    break
                else:
                    print(f"❌ Action invalide. Choisissez parmi : {actions}")
            except (KeyboardInterrupt, EOFError):
                print("\n🚪 Jeu interrompu.")
                return total_reward, steps
        
        state, reward, done, *_ = env.step(action)
        total_reward += reward
        steps += 1
        
        print(f"➡️  Récompense reçue : {reward}")
        
        if done:
            print("\n🎯 Jeu terminé !")
            env.render()
            break
    
    print(f"📊 Score final : {total_reward} en {steps} étapes")
    return total_reward, steps

def play_human_monty_hall_level1(env):
    """Mode agent humain pour Monty Hall Level 1."""
    print("=== MODE AGENT HUMAIN - MONTY HALL LEVEL 1 ===")
    print("Règles : Choisissez une porte (A, B, C), puis décidez de garder ou changer")
    print("Tapez 'quit' pour arrêter")
    
    state = env.reset()
    total_reward = 0
    steps = 0
    
    while True:
        print(f"\n--- Étape {steps + 1} ---")
        env.render()
        print(f"État actuel : {state}")
        print(f"Récompense totale : {total_reward}")
        
        actions = env.get_actions(state)
        if not actions:
            print("🎯 Jeu terminé ! Aucune action disponible.")
            break
            
        print(f"Actions possibles : {actions}")
        
        while True:
            try:
                action = input("Votre action : ").strip().upper()
                if action.lower() == 'quit':
                    print("🚪 Jeu quitté par l'utilisateur.")
                    return total_reward, steps
                if action.lower() in [a.lower() for a in actions]:
                    # Convertir en format correct
                    for a in actions:
                        if a.lower() == action.lower():
                            action = a
                            break
                    break
                else:
                    print(f"❌ Action invalide. Choisissez parmi : {actions}")
            except (KeyboardInterrupt, EOFError):
                print("\n🚪 Jeu interrompu.")
                return total_reward, steps
        
        state, reward, done, *_ = env.step(action)
        total_reward += reward
        steps += 1
        
        print(f"➡️  Récompense reçue : {reward}")
        
        if done:
            print("\n🎯 Jeu terminé !")
            env.render()
            break
    
    print(f"📊 Score final : {total_reward} en {steps} étapes")
    return total_reward, steps

def play_human_monty_hall_level2(env):
    """Mode agent humain pour Monty Hall Level 2."""
    print("=== MODE AGENT HUMAIN - MONTY HALL LEVEL 2 ===")
    print("Règles : Choisissez des portes successivement, une porte sera retirée à chaque fois")
    print("Tapez 'quit' pour arrêter")
    
    state = env.reset()
    total_reward = 0
    steps = 0
    
    while True:
        print(f"\n--- Étape {steps + 1} ---")
        env.render()
        print(f"État actuel : {state}")
        print(f"Récompense totale : {total_reward}")
        
        actions = env.get_actions(state)
        if not actions:
            print("🎯 Jeu terminé ! Aucune action disponible.")
            break
            
        print(f"Actions possibles : {actions}")
        
        while True:
            try:
                action = input("Votre action : ").strip().upper()
                if action.lower() == 'quit':
                    print("🚪 Jeu quitté par l'utilisateur.")
                    return total_reward, steps
                if action in actions:
                    break
                else:
                    print(f"❌ Action invalide. Choisissez parmi : {actions}")
            except (KeyboardInterrupt, EOFError):
                print("\n🚪 Jeu interrompu.")
                return total_reward, steps
        
        state, reward, done, *_ = env.step(action)
        total_reward += reward
        steps += 1
        
        print(f"➡️  Récompense reçue : {reward}")
        
        if done:
            print("\n🎯 Jeu terminé !")
            env.render()
            break
    
    print(f"📊 Score final : {total_reward} en {steps} étapes")
    return total_reward, steps

def play_human_rock_paper_scissors(env):
    """Mode agent humain pour Rock Paper Scissors."""
    print("=== MODE AGENT HUMAIN - ROCK PAPER SCISSORS ===")
    print("Actions disponibles : rock, paper, scissors")
    print("Tapez 'quit' pour arrêter")
    
    state = env.reset()
    total_reward = 0
    steps = 0
    
    while True:
        print(f"\n--- Round {steps + 1} ---")
        env.render()
        print(f"État actuel : {state}")
        print(f"Récompense totale : {total_reward}")
        
        actions = env.get_actions(state)
        if not actions:
            print("🎯 Jeu terminé ! Aucune action disponible.")
            break
            
        print(f"Actions possibles : {actions}")
        
        while True:
            try:
                action = input("Votre action : ").strip().lower()
                if action == 'quit':
                    print("🚪 Jeu quitté par l'utilisateur.")
                    return total_reward, steps
                if action in actions:
                    break
                else:
                    print(f"❌ Action invalide. Choisissez parmi : {actions}")
            except (KeyboardInterrupt, EOFError):
                print("\n🚪 Jeu interrompu.")
                return total_reward, steps
        
        state, reward, done, *_ = env.step(action)
        total_reward += reward
        steps += 1
        
        print(f"➡️  Récompense reçue : {reward}")
        if reward > 0:
            print("🎉 Vous avez gagné ce round !")
        elif reward < 0:
            print("😞 Vous avez perdu ce round...")
        else:
            print("🤝 Égalité ce round.")
        
        if done:
            print("\n🎯 Jeu terminé !")
            env.render()
            break
    
    print(f"📊 Score final : {total_reward} en {steps} rounds")
    return total_reward, steps

def play_human_secret_env(env, env_name="Secret Environment"):
    """Mode agent humain pour les environnements secrets."""
    print(f"=== MODE AGENT HUMAIN - {env_name.upper()} ===")
    print("Environnement secret : explorez et découvrez les règles !")
    print("Tapez 'quit' pour arrêter")
    
    env.reset()
    total_reward = 0
    steps = 0
    
    while True:
        print(f"\n--- Étape {steps + 1} ---")
        
        # Affichage de l'état (utilise display() des secret envs)
        try:
            env.display()
        except:
            print(f"État actuel : {env.state_id()}")
        
        print(f"Score actuel : {total_reward}")
        
        if env.is_game_over():
            print("🎯 Jeu terminé !")
            break
        
        # Actions disponibles
        try:
            actions = env.available_actions()
            if len(actions) == 0:
                print("🎯 Aucune action disponible - Jeu terminé !")
                break
        except:
            print("❌ Erreur lors de la récupération des actions disponibles.")
            break
            
        print(f"Actions possibles : {list(actions)}")
        
        while True:
            try:
                action_str = input("Votre action (numéro) : ").strip()
                if action_str.lower() == 'quit':
                    print("🚪 Jeu quitté par l'utilisateur.")
                    return total_reward, steps
                try:
                    action = int(action_str)
                    if action in actions:
                        break
                    else:
                        print(f"❌ Action invalide. Choisissez parmi : {list(actions)}")
                except ValueError:
                    print("❌ Veuillez entrer un numéro d'action valide.")
            except (KeyboardInterrupt, EOFError):
                print("\n🚪 Jeu interrompu.")
                return total_reward, steps
        
        # Exécuter l'action
        try:
            old_score = env.score()
            env.step(action)
            new_score = env.score()
            reward = new_score - old_score
            total_reward += reward
            steps += 1
            
            print(f"➡️  Récompense reçue : {reward}")
            
        except Exception as e:
            print(f"❌ Erreur lors de l'exécution de l'action : {e}")
            break
    
    try:
        final_score = env.score()
        print(f"📊 Score final : {final_score} en {steps} étapes")
    except:
        print(f"📊 Récompense totale : {total_reward} en {steps} étapes")
    
    return total_reward, steps

def play_human_environment(env, env_type=None):
    """
    Interface universelle pour jouer manuellement dans n'importe quel environnement.
    
    Args:
        env: L'environnement RL
        env_type: Type d'environnement (optionnel, auto-détecté si None)
    
    Returns:
        tuple: (total_reward, steps)
    """
    
    # Auto-détection du type d'environnement si non spécifié
    if env_type is None:
        env_class_name = env.__class__.__name__.lower()
        if 'gridworld' in env_class_name:
            env_type = 'gridworld'
        elif 'lineworld' in env_class_name:
            env_type = 'lineworld'
        elif 'montyhall' in env_class_name and 'level1' in env_class_name:
            env_type = 'monty_hall_level1'
        elif 'montyhall' in env_class_name and 'level2' in env_class_name:
            env_type = 'monty_hall_level2'
        elif 'rockpaperscissors' in env_class_name:
            env_type = 'rock_paper_scissors'
        elif 'secretenv' in env_class_name:
            env_type = 'secret_env'
        else:
            env_type = 'generic'
    
    # Dispatch vers la fonction appropriée
    if env_type == 'gridworld':
        return play_human_gridworld(env)
    elif env_type == 'lineworld':
        return play_human_lineworld(env)
    elif env_type == 'monty_hall_level1':
        return play_human_monty_hall_level1(env)
    elif env_type == 'monty_hall_level2':
        return play_human_monty_hall_level2(env)
    elif env_type == 'rock_paper_scissors':
        return play_human_rock_paper_scissors(env)
    elif env_type == 'secret_env':
        return play_human_secret_env(env, env.__class__.__name__)
    else:
        print(f"⚠️  Type d'environnement '{env_type}' non reconnu.")
        print("Types supportés : gridworld, lineworld, monty_hall_level1, monty_hall_level2, rock_paper_scissors, secret_env")
        return 0, 0

# Fonction pratique pour notebook Jupyter
def start_human_mode(env, env_type=None):
    """
    Démarre le mode agent humain pour un environnement donné.
    Utilisable facilement dans un notebook Jupyter.
    
    Usage:
        from rl_utils.human_agent import start_human_mode
        from rl_envs.grid_world import GridWorldEnv
        
        env = GridWorldEnv()
        start_human_mode(env)
    """
    try:
        total_reward, steps = play_human_environment(env, env_type)
        print(f"\n🏁 Session terminée : {total_reward} points en {steps} étapes.")
        return total_reward, steps
    except Exception as e:
        print(f"❌ Erreur durant le mode humain : {e}")
        return 0, 0

if __name__ == "__main__":
    print("Module Human Agent - Mode démo")
    print("Importez ce module dans vos notebooks pour utiliser le mode agent humain.")
    print("\nExemple d'utilisation :")
    print("from rl_utils.human_agent import start_human_mode")
    print("from rl_envs.grid_world import GridWorldEnv")
    print("env = GridWorldEnv()")
    print("start_human_mode(env)") 