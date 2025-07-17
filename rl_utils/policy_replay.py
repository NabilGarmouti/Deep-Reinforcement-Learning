#!/usr/bin/env python3
"""
Module pour sauvegarder, charger et rejouer des politiques d'agents RL sans réapprendre.
Supporte tous les algorithmes du projet : Q-Learning, SARSA, Monte Carlo, etc.
"""

import sys
import os
import pickle
import json
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def save_policy(agent, env_name, algorithm_name, filepath=None, metadata=None):
    """
    Sauvegarde la politique d'un agent entraîné.
    
    Args:
        agent: L'agent entraîné (avec Q-table ou politique)
        env_name: Nom de l'environnement
        algorithm_name: Nom de l'algorithme
        filepath: Chemin de sauvegarde (optionnel, auto-généré si None)
        metadata: Métadonnées supplémentaires (dict)
    
    Returns:
        str: Chemin du fichier sauvegardé
    """
    # Créer le dossier saved_models s'il n'existe pas
    save_dir = "saved_models"
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
    
    # Génération automatique du nom de fichier si non fourni
    if filepath is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(save_dir, f"{algorithm_name}_{env_name}_{timestamp}.pkl")
    
    # Collecte des données à sauvegarder
    save_data = {
        'algorithm_name': algorithm_name,
        'env_name': env_name,
        'timestamp': datetime.now().isoformat(),
        'metadata': metadata or {}
    }
    
    # Extraction de la politique/Q-table selon le type d'algorithme
    try:
        if hasattr(agent, 'Q'):
            save_data['Q_table'] = dict(agent.Q)
            save_data['data_type'] = 'Q_table'
        elif hasattr(agent, 'policy'):
            save_data['policy'] = agent.policy
            save_data['data_type'] = 'policy'
        elif hasattr(agent, 'V'):
            save_data['V_function'] = agent.V
            save_data['policy'] = agent.policy if hasattr(agent, 'policy') else None
            save_data['data_type'] = 'value_function'
        else:
            raise ValueError("Agent ne possède ni Q-table, ni politique, ni fonction de valeur")
        
        # Sauvegarde des hyperparamètres de l'agent
        if hasattr(agent, 'alpha'):
            save_data['hyperparams'] = {
                'alpha': agent.alpha if hasattr(agent, 'alpha') else None,
                'gamma': agent.gamma if hasattr(agent, 'gamma') else None,
                'epsilon': agent.epsilon if hasattr(agent, 'epsilon') else None,
                'episodes': agent.episodes if hasattr(agent, 'episodes') else None
            }
        
    except Exception as e:
        print(f"⚠️  Erreur lors de l'extraction des données de l'agent : {e}")
        save_data['error'] = str(e)
    
    # Sauvegarde
    try:
        with open(filepath, 'wb') as f:
            pickle.dump(save_data, f)
        print(f"✅ Politique sauvegardée : {filepath}")
        return filepath
    except Exception as e:
        print(f"❌ Erreur lors de la sauvegarde : {e}")
        return None

def load_policy(filepath):
    """
    Charge une politique sauvegardée.
    
    Args:
        filepath: Chemin vers le fichier de politique
    
    Returns:
        dict: Données de la politique chargée
    """
    try:
        with open(filepath, 'rb') as f:
            save_data = pickle.load(f)
        print(f"✅ Politique chargée : {filepath}")
        return save_data
    except Exception as e:
        print(f"❌ Erreur lors du chargement : {e}")
        return None

def create_agent_from_saved_policy(policy_data, env):
    """
    Recrée un agent à partir d'une politique sauvegardée.
    
    Args:
        policy_data: Données de politique chargées avec load_policy()
        env: Environnement pour l'agent
    
    Returns:
        agent: Agent reconstruit avec la politique chargée
    """
    algorithm_name = policy_data.get('algorithm_name', '').lower()
    
    try:
        # Import dynamique des algorithmes
        if 'qlearning' in algorithm_name:
            from rl_algorithms.q_learning import QLearning
            agent = QLearning(env)
        elif 'sarsa' in algorithm_name:
            from rl_algorithms.sarsa import Sarsa
            agent = Sarsa(env)
        elif 'td' in algorithm_name or 'tdlearning' in algorithm_name:
            from rl_algorithms.td_learning import TDLearning
            agent = TDLearning(env)
        elif 'monte' in algorithm_name and 'carlo' in algorithm_name:
            if 'es' in algorithm_name:
                from rl_algorithms.monte_carlo_es import MonteCarloES
                agent = MonteCarloES(env)
            elif 'on' in algorithm_name:
                from rl_algorithms.monte_carlo_on_policy import MonteCarloOnPolicy
                agent = MonteCarloOnPolicy(env)
            elif 'off' in algorithm_name:
                from rl_algorithms.monte_carlo_off_policy import MonteCarloOffPolicy
                agent = MonteCarloOffPolicy(env)
            else:
                from rl_algorithms.monte_carlo import MonteCarlo
                agent = MonteCarlo(env)
        elif 'dyna' in algorithm_name:
            from rl_algorithms.dyna_q import DynaQ
            agent = DynaQ(env)
        elif 'policy' in algorithm_name and 'iteration' in algorithm_name:
            from rl_algorithms.policy_iteration import PolicyIteration
            agent = PolicyIteration(env)
        elif 'value' in algorithm_name and 'iteration' in algorithm_name:
            from rl_algorithms.value_iteration import ValueIteration
            agent = ValueIteration(env)
        else:
            print(f"⚠️  Algorithme '{algorithm_name}' non reconnu, création d'un agent Q-Learning par défaut")
            from rl_algorithms.q_learning import QLearning
            agent = QLearning(env)
        
        # Restauration des hyperparamètres si disponibles
        if 'hyperparams' in policy_data:
            hyperparams = policy_data['hyperparams']
            for param, value in hyperparams.items():
                if value is not None and hasattr(agent, param):
                    setattr(agent, param, value)
        
        # Restauration de la Q-table ou politique
        if policy_data.get('data_type') == 'Q_table' and 'Q_table' in policy_data:
            agent.Q = policy_data['Q_table']
        elif policy_data.get('data_type') == 'policy' and 'policy' in policy_data:
            agent.policy = policy_data['policy']
        elif policy_data.get('data_type') == 'value_function':
            if 'V_function' in policy_data:
                agent.V = policy_data['V_function']
            if 'policy' in policy_data and policy_data['policy'] is not None:
                agent.policy = policy_data['policy']
        
        print(f"✅ Agent {algorithm_name} recréé avec la politique chargée")
        return agent
        
    except Exception as e:
        print(f"❌ Erreur lors de la création de l'agent : {e}")
        return None

def replay_policy(agent, env, num_episodes=5, render=True, verbose=True):
    """
    Rejoue la politique d'un agent dans un environnement sans réapprendre.
    
    Args:
        agent: Agent avec politique chargée
        env: Environnement de test
        num_episodes: Nombre d'épisodes à jouer
        render: Si True, affiche l'environnement
        verbose: Si True, affiche les détails
    
    Returns:
        list: Liste des récompenses par épisode
    """
    rewards_per_episode = []
    
    if verbose:
        print(f"🎮 Début du replay de politique ({num_episodes} épisodes)")
    
    for episode in range(num_episodes):
        state = env.reset()
        total_reward = 0
        steps = 0
        max_steps = 1000  # Limite de sécurité
        
        if verbose:
            print(f"\n--- Épisode {episode + 1} ---")
        
        if render:
            print("État initial :")
            env.render()
        
        done = False
        while not done and steps < max_steps:
            # Choix de l'action selon la politique apprise (sans exploration)
            if hasattr(agent, 'extract_policy'):
                policy = agent.extract_policy()
                if state in policy and policy[state]:
                    action = policy[state][0]  # Prendre la première action (meilleure)
                else:
                    actions = env.get_actions(state)
                    action = actions[0] if actions else None
            elif hasattr(agent, 'choose_action'):
                # Temporairement désactiver l'exploration pour le replay
                old_epsilon = getattr(agent, 'epsilon', 0)
                agent.epsilon = 0  # Politique pure sans exploration
                action = agent.choose_action(state)
                agent.epsilon = old_epsilon  # Restaurer epsilon
            else:
                # Fallback : action aléatoire
                actions = env.get_actions(state)
                action = actions[0] if actions else None
            
            if action is None:
                break
            
            if verbose:
                print(f"Étape {steps + 1}: Action = {action}")
            
            state, reward, done, *_ = env.step(action)
            total_reward += reward
            steps += 1
            
            if render:
                env.render()
            
            if verbose:
                print(f"Nouvel état : {state}, Récompense : {reward}")
        
        rewards_per_episode.append(total_reward)
        
        if verbose:
            print(f"🏁 Épisode {episode + 1} terminé : {total_reward} points en {steps} étapes")
    
    if verbose:
        avg_reward = np.mean(rewards_per_episode)
        print(f"\n📊 Résultats du replay :")
        print(f"  Récompense moyenne : {avg_reward:.2f}")
        print(f"  Récompenses par épisode : {rewards_per_episode}")
    
    return rewards_per_episode

def list_saved_policies(save_dir="saved_models"):
    """
    Liste toutes les politiques sauvegardées.
    
    Args:
        save_dir: Dossier contenant les politiques sauvegardées
    
    Returns:
        list: Liste des fichiers de politique
    """
    if not os.path.exists(save_dir):
        print(f"📁 Dossier {save_dir} non trouvé")
        return []
    
    policy_files = [f for f in os.listdir(save_dir) if f.endswith('.pkl')]
    
    if not policy_files:
        print(f"📁 Aucune politique sauvegardée trouvée dans {save_dir}")
        return []
    
    print(f"📁 Politiques sauvegardées dans {save_dir} :")
    for i, filepath in enumerate(policy_files):
        print(f"  {i+1}. {filepath}")
    
    return [os.path.join(save_dir, f) for f in policy_files]

def compare_policies(policy_files, env, num_episodes=10):
    """
    Compare les performances de plusieurs politiques sauvegardées.
    
    Args:
        policy_files: Liste des chemins vers les fichiers de politique
        env: Environnement de test
        num_episodes: Nombre d'épisodes par politique
    
    Returns:
        dict: Résultats de comparaison
    """
    results = {}
    
    for policy_file in policy_files:
        print(f"\n🔍 Test de {os.path.basename(policy_file)}")
        
        # Charger la politique
        policy_data = load_policy(policy_file)
        if policy_data is None:
            continue
        
        # Créer l'agent
        agent = create_agent_from_saved_policy(policy_data, env)
        if agent is None:
            continue
        
        # Tester la politique
        rewards = replay_policy(agent, env, num_episodes, render=False, verbose=False)
        
        results[os.path.basename(policy_file)] = {
            'rewards': rewards,
            'mean_reward': np.mean(rewards),
            'std_reward': np.std(rewards),
            'algorithm': policy_data.get('algorithm_name', 'Unknown'),
            'env_name': policy_data.get('env_name', 'Unknown')
        }
        
        print(f"  Récompense moyenne : {np.mean(rewards):.2f} ± {np.std(rewards):.2f}")
    
    # Affichage du classement
    if results:
        print(f"\n🏆 Classement des politiques :")
        sorted_results = sorted(results.items(), key=lambda x: x[1]['mean_reward'], reverse=True)
        for i, (name, data) in enumerate(sorted_results):
            print(f"  {i+1}. {name}: {data['mean_reward']:.2f} ± {data['std_reward']:.2f} ({data['algorithm']})")
    
    return results

def save_and_replay_demo(agent, env, env_name, algorithm_name, num_replay_episodes=3):
    """
    Démo complète : sauvegarde une politique et la rejoue immédiatement.
    
    Args:
        agent: Agent entraîné
        env: Environnement
        env_name: Nom de l'environnement
        algorithm_name: Nom de l'algorithme
        num_replay_episodes: Nombre d'épisodes de replay
    
    Returns:
        tuple: (filepath, replay_rewards)
    """
    print("🎯 === DÉMO SAUVEGARDE ET REPLAY ===")
    
    # 1. Sauvegarde
    filepath = save_policy(agent, env_name, algorithm_name)
    if filepath is None:
        return None, []
    
    # 2. Chargement
    policy_data = load_policy(filepath)
    if policy_data is None:
        return filepath, []
    
    # 3. Recréation de l'agent
    new_agent = create_agent_from_saved_policy(policy_data, env)
    if new_agent is None:
        return filepath, []
    
    # 4. Replay
    print(f"\n🎮 Replay de la politique chargée...")
    rewards = replay_policy(new_agent, env, num_replay_episodes, render=True, verbose=True)
    
    print(f"\n✅ Démo terminée : politique sauvée dans {filepath}")
    return filepath, rewards

if __name__ == "__main__":
    print("Module Policy Replay - Mode démo")
    print("Utilisez ce module pour sauvegarder et rejouer des politiques d'agents RL.")
    print("\nFonctions principales :")
    print("- save_policy(agent, env_name, algorithm_name)")
    print("- load_policy(filepath)")
    print("- replay_policy(agent, env)")
    print("- save_and_replay_demo(agent, env, env_name, algorithm_name)") 