#!/usr/bin/env python3
"""
Script de démonstration pour jouer manuellement dans les environnements RL.
Permet de tester tous les environnements en mode agent humain.
"""

import sys
import os

# Ajout du chemin du projet
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from rl_utils.human_agent import start_human_mode
from rl_envs.grid_world import GridWorldEnv
from rl_envs.line_world import LineWorldEnv
from rl_envs.monty_hall_level1 import MontyHallLevel1Env
from rl_envs.monty_hall_level2 import MontyHallLevel2Env
from rl_envs.rock_paper_scissors import RockPaperScissorsEnv

def main():
    """Menu principal pour choisir l'environnement à jouer."""
    print("🎮 === MODE JEU HUMAIN - ENVIRONNEMENTS RL === 🎮")
    print()
    print("Choisissez un environnement pour jouer :")
    print("1. GridWorld (grille 3x3)")
    print("2. LineWorld (ligne de 5 cases)")
    print("3. Monty Hall Level 1")
    print("4. Monty Hall Level 2") 
    print("5. Rock Paper Scissors")
    print("6. Secret Environment 0")
    print("7. Secret Environment 1")
    print("8. Secret Environment 2")
    print("9. Secret Environment 3")
    print("0. Quitter")
    print()
    
    while True:
        try:
            choix = input("Votre choix (0-9) : ").strip()
            
            if choix == "0":
                print("👋 Au revoir !")
                break
                
            elif choix == "1":
                print("\n🎯 Lancement GridWorld...")
                env = GridWorldEnv(shape=(3, 3))
                start_human_mode(env, "gridworld")
                
            elif choix == "2":
                print("\n🎯 Lancement LineWorld...")
                env = LineWorldEnv(size=5)  # Utiliser 'size' au lieu de 'length'
                start_human_mode(env, "lineworld")
                
            elif choix == "3":
                print("\n🎯 Lancement Monty Hall Level 1...")
                env = MontyHallLevel1Env()
                start_human_mode(env, "monty_hall_level1")
                
            elif choix == "4":
                print("\n🎯 Lancement Monty Hall Level 2...")
                env = MontyHallLevel2Env()
                start_human_mode(env, "monty_hall_level2")
                
            elif choix == "5":
                print("\n🎯 Lancement Rock Paper Scissors...")
                env = RockPaperScissorsEnv()
                start_human_mode(env, "rock_paper_scissors")
                
            elif choix in ["6", "7", "8", "9"]:
                env_num = int(choix) - 6
                print(f"\n🎯 Lancement Secret Environment {env_num}...")
                try:
                    # Essayer différents chemins d'import pour les environnements secrets
                    try:
                        from exemples.secret_envs_wrapper import SecretEnvs
                    except ImportError:
                        import sys
                        sys.path.append('exemples')
                        from secret_envs_wrapper import SecretEnvs
                    
                    env = SecretEnvs(env_num)
                    start_human_mode(env, "secret_env")
                except ImportError:
                    print("❌ Erreur : Secret environments non disponibles.")
                    print("Vérifiez que le wrapper secret_envs_wrapper.py existe dans le dossier 'exemples'.")
                except Exception as e:
                    print(f"❌ Erreur lors du chargement de l'environnement secret {env_num} : {e}")
                
            else:
                print("❌ Choix invalide. Entrez un nombre entre 0 et 9.")
                
            print("\n" + "="*50)
            print("Voulez-vous essayer un autre environnement ?")
            
        except (KeyboardInterrupt, EOFError):
            print("\n👋 Jeu interrompu. Au revoir !")
            break
        except Exception as e:
            print(f"❌ Erreur inattendue : {e}")
            print("Veuillez réessayer.")

if __name__ == "__main__":
    main() 