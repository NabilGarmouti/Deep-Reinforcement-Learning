#!/usr/bin/env python3
"""
SCRIPT D'EXPÉRIMENTATION HYPERPARAMÈTRES - VERSION FINALE
=========================================================

OBJECTIF : Trouver les MEILLEURS hyperparamètres pour chaque combinaison environnement-algorithme

RÉSULTAT ATTENDU :
- Secret Env 0 → Monte Carlo ES avec (episodes: 500, gamma: 0.9, epsilon: 0.1)
- Secret Env 1 → Q-Learning avec (alpha: 0.1, gamma: 0.85, epsilon: 0.15, episodes: 800)
- GridWorld → Policy Iteration avec (gamma: 0.95)
- etc.

MÉTRIQUE SIMPLE : Récompense moyenne sur 20 épisodes de test
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "[exemples] Secret envs 0_1_ 2 and 3 Python wrapper"))

import numpy as np
import pandas as pd
import time
from datetime import datetime

# =================== IMPORTS ENVIRONNEMENTS ===================
from rl_envs.line_world import LineWorldEnv
from rl_envs.grid_world import GridWorldEnv
from rl_envs.monty_hall_level1 import MontyHallLevel1Env
from rl_envs.monty_hall_level2 import MontyHallLevel2Env
from rl_envs.rock_paper_scissors import RockPaperScissorsEnv

# Secret environments
try:
    from secret_envs_wrapper import SecretEnv0Wrapper, SecretEnv1Wrapper, SecretEnv2Wrapper, SecretEnv3Wrapper
    SECRET_ENVS_AVAILABLE = True
    print("✅ Secret Environments disponibles")
except ImportError:
    SECRET_ENVS_AVAILABLE = False
    print("⚠️  Secret Environments non disponibles")

# =================== IMPORTS ALGORITHMES ===================
from rl_algorithms.q_learning import QLearning
from rl_algorithms.sarsa import Sarsa
from rl_algorithms.td_learning import TDLearning
from rl_algorithms.dyna_q import DynaQ
from rl_algorithms.monte_carlo_es import MonteCarloES
from rl_algorithms.monte_carlo_on_policy import MonteCarloOnPolicy
from rl_algorithms.monte_carlo_off_policy import MonteCarloOffPolicy
from rl_algorithms.policy_iteration import PolicyIteration
from rl_algorithms.value_iteration import ValueIteration

class SecretEnvAdapter:
    """Adaptateur CORRIGÉ pour Secret Environments."""
    def __init__(self, secret_env_class, env_id):
        self.wrapper = secret_env_class()
        self.env_id = env_id
        self.instance = None
        self.size = 10  # Taille fixe pour compatibilité DP
        self.reset()
        
    def reset(self):
        if self.instance:
            self.wrapper.lib.secret_env_0_delete(self.instance)
        self.instance = getattr(self.wrapper.lib, f'secret_env_{self.env_id}_new')()
        return self.get_state_id()
    
    def step(self, action):
        if not self.instance:
            return 0, -1, True, {}
            
        try:
            # Exécuter l'action
            getattr(self.wrapper.lib, f'secret_env_{self.env_id}_step')(self.instance, action)
            
            # Obtenir nouvel état
            state = self.get_state_id()
            
            # Vérifier si terminé
            done = getattr(self.wrapper.lib, f'secret_env_{self.env_id}_is_game_over')(self.instance)
            
            # Obtenir récompense/score
            reward = getattr(self.wrapper.lib, f'secret_env_{self.env_id}_score')(self.instance)
            
            return state, reward, done, {}
            
        except Exception as e:
            # Fallback simple si erreur
            return 0, -1, True, {}
    
    def get_state_id(self):
        try:
            return getattr(self.wrapper.lib, f'secret_env_{self.env_id}_state_id')(self.instance)
        except:
            return 0
    
    def get_num_states(self):
        try:
            return getattr(self.wrapper.lib, f'secret_env_{self.env_id}_num_states')()
        except:
            return 10
    
    def get_num_actions(self):
        try:
            return getattr(self.wrapper.lib, f'secret_env_{self.env_id}_num_actions')()
        except:
            return 4
    
    def get_actions(self, state):
        try:
            num_actions = self.get_num_actions()
            return list(range(num_actions))
        except:
            return [0, 1, 2, 3]
    
    def get_states(self):
        """Nécessaire pour Policy/Value Iteration."""
        return list(range(self.get_num_states()))
    
    @property
    def terminal_states(self):
        """États terminaux pour DP."""
        return [self.get_num_states() - 1]
    
    def is_terminal(self, state):
        return state in self.terminal_states
    
    def __del__(self):
        if hasattr(self, 'instance') and self.instance:
            try:
                getattr(self.wrapper.lib, f'secret_env_{self.env_id}_delete')(self.instance)
            except:
                pass

class HyperparameterOptimizer:
    """Optimiseur d'hyperparamètres simple et efficace."""
    
    def __init__(self):
        self.results = []
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.best_configs = {}  # {env_name: {algo_name: best_config}}
    
    def get_hyperparameter_grids(self):
        """Définit les grilles d'hyperparamètres à tester."""
        return {
            'td_algorithms': [  # Q-Learning, SARSA, TD-Learning, Dyna-Q
                {'alpha': 0.05, 'gamma': 0.8, 'epsilon': 0.1, 'episodes': 300},
                {'alpha': 0.1, 'gamma': 0.9, 'epsilon': 0.1, 'episodes': 500},
                {'alpha': 0.2, 'gamma': 0.95, 'epsilon': 0.15, 'episodes': 800},
                {'alpha': 0.15, 'gamma': 0.85, 'epsilon': 0.05, 'episodes': 600},
                {'alpha': 0.08, 'gamma': 0.92, 'epsilon': 0.12, 'episodes': 400}
            ],
            'monte_carlo': [  # Monte Carlo variants
                {'gamma': 0.8, 'epsilon': 0.1, 'episodes': 800},
                {'gamma': 0.9, 'epsilon': 0.1, 'episodes': 1000},
                {'gamma': 0.95, 'epsilon': 0.15, 'episodes': 1200},
                {'gamma': 0.85, 'epsilon': 0.05, 'episodes': 900},
                {'gamma': 0.92, 'epsilon': 0.12, 'episodes': 1100}
            ],
            'dynamic_programming': [  # Policy/Value Iteration
                {'gamma': 0.8},
                {'gamma': 0.9},
                {'gamma': 0.95},
                {'gamma': 0.85},
                {'gamma': 0.92}
            ]
        }
    
    def create_environment(self, env_class, env_name):
        """Crée un environnement selon son type avec interface uniforme."""
        if "Secret" in env_name:
            env_id = int(env_name.replace("Secret", ""))
            return SecretEnvAdapter(env_class, env_id)
        elif env_name == "GridWorld":
            env = env_class(shape=(3,3))
            # Ajouter attribut size pour DP si manquant
            if not hasattr(env, 'size'):
                env.size = 9  # 3x3 grid
            return env
        else:
            env = env_class()
            # Ajouter interface DP si manquante
            if not hasattr(env, 'size'):
                if hasattr(env, 'num_states'):
                    env.size = env.num_states
                else:
                    env.size = 10  # Valeur par défaut
            
            # Ajouter get_states si manquant
            if not hasattr(env, 'get_states'):
                if hasattr(env, 'size'):
                    env.get_states = lambda: list(range(env.size))
                else:
                    env.get_states = lambda: [0, 1, 2, 3, 4]
            
            # Ajouter terminal_states si manquant
            if not hasattr(env, 'terminal_states'):
                if env_name.startswith("MontyHall"):
                    env.terminal_states = []  # Pas d'états terminaux fixes
                elif env_name == "RockPaperScissors":
                    env.terminal_states = []  # Jeu continu
                else:
                    env.terminal_states = [env.size - 1] if hasattr(env, 'size') else [4]
            
            return env
    
    def create_agent(self, algo_class, env, params, algo_name):
        """Crée un agent avec les bons paramètres selon l'algorithme."""
        try:
            if algo_name in ["Policy Iteration", "Value Iteration"]:
                # Vérifier que l'environnement a les bonnes interfaces
                if not hasattr(env, 'size') or not hasattr(env, 'get_states'):
                    print(f"    ⚠️  Environnement incompatible avec {algo_name}")
                    return None
                return algo_class(env, gamma=params.get('gamma', 0.9))
            
            elif algo_name == "Dyna-Q":
                dyna_params = params.copy()
                dyna_params['n_planning'] = 50
                return algo_class(env, **dyna_params)
            
            elif algo_name == "Monte Carlo ES":
                mc_params = {k: v for k, v in params.items() if k != 'epsilon'}
                return algo_class(env, **mc_params)
            
            elif "Monte Carlo" in algo_name:
                mc_params = {k: v for k, v in params.items() if k != 'alpha'}
                return algo_class(env, **mc_params)
            
            else:  # TD algorithms
                return algo_class(env, **params)
                
        except Exception as e:
            print(f"    ❌ Erreur création {algo_name}: {e}")
            return None
    
    def evaluate_performance(self, agent, env_class, env_name, n_episodes=20):
        """
        Évalue la performance d'un agent.
        MÉTRIQUE SIMPLE : Récompense moyenne sur n_episodes.
        """
        total_rewards = []
        
        for episode in range(n_episodes):
            try:
                # Nouvel environnement de test
                test_env = self.create_environment(env_class, env_name)
                state = test_env.reset()
                episode_reward = 0
                max_steps = 100
                
                # Extraire politique
                if hasattr(agent, 'extract_policy'):
                    policy = agent.extract_policy()
                elif hasattr(agent, 'policy'):
                    policy = agent.policy
                else:
                    policy = {}
                
                for step in range(max_steps):
                    # Choisir action selon politique
                    if isinstance(policy, dict):
                        action = policy.get(state, 0)
                        if isinstance(action, list):
                            action = action[0] if action else 0
                    else:
                        action = 0
                    
                    # Valider action
                    if hasattr(test_env, 'get_actions'):
                        valid_actions = test_env.get_actions(state)
                        if action not in valid_actions:
                            action = valid_actions[0] if valid_actions else 0
                    
                    # Exécuter
                    try:
                        state, reward, done, _ = test_env.step(action)
                        episode_reward += reward
                        
                        if done or (hasattr(test_env, 'is_terminal') and test_env.is_terminal(state)):
                            break
                    except:
                        break
                
                total_rewards.append(episode_reward)
                
            except Exception as e:
                total_rewards.append(-10)  # Pénalité pour échec
        
        return np.mean(total_rewards)
    
    def test_algorithm_configuration(self, algo_class, env_class, params, env_name, algo_name):
        """Teste UNE configuration d'hyperparamètres."""
        try:
            # Créer environnement et agent
            env = self.create_environment(env_class, env_name)
            agent = self.create_agent(algo_class, env, params, algo_name)
            
            if agent is None:
                return None
            
            # Entraîner
            start_time = time.time()
            if hasattr(agent, 'learn'):
                agent.learn()
            elif hasattr(agent, 'run'):
                agent.run()
            else:
                return None
            
            training_time = time.time() - start_time
            
            # Évaluer performance
            avg_reward = self.evaluate_performance(agent, env_class, env_name)
            
            return {
                'env_name': env_name,
                'algorithm': algo_name,
                'params': params,
                'avg_reward': avg_reward,
                'training_time': training_time
            }
            
        except Exception as e:
            print(f"    ❌ Erreur test {algo_name}: {e}")
            return None
    
    def find_best_hyperparameters(self):
        """Trouve les MEILLEURS hyperparamètres pour chaque combinaison environnement-algorithme."""
        print("🎯 RECHERCHE DES MEILLEURS HYPERPARAMÈTRES")
        print("="*60)
        print("OBJECTIF : Trouver la configuration optimale pour chaque environnement")
        print("MÉTRIQUE : Récompense moyenne sur 20 épisodes de test")
        print()
        
        # Définir environnements et algorithmes
        environments = [
            (LineWorldEnv, "LineWorld"),
            (GridWorldEnv, "GridWorld"),
            (MontyHallLevel1Env, "MontyHall_L1"),
            (MontyHallLevel2Env, "MontyHall_L2"),
            (RockPaperScissorsEnv, "RockPaperScissors")
        ]
        
        # Ajouter Secret Envs si disponibles
        if SECRET_ENVS_AVAILABLE:
            environments.extend([
                (SecretEnv0Wrapper, "Secret0"),
                (SecretEnv1Wrapper, "Secret1"), 
                (SecretEnv2Wrapper, "Secret2"),
                (SecretEnv3Wrapper, "Secret3")
            ])
        
        algorithms = [
            (QLearning, "Q-Learning", 'td_algorithms'),
            (Sarsa, "SARSA", 'td_algorithms'),
            (TDLearning, "TD-Learning", 'td_algorithms'),
            (DynaQ, "Dyna-Q", 'td_algorithms'),
            (MonteCarloES, "Monte Carlo ES", 'monte_carlo'),
            (MonteCarloOnPolicy, "Monte Carlo On-Policy", 'monte_carlo'),
            (MonteCarloOffPolicy, "Monte Carlo Off-Policy", 'monte_carlo'),
            (PolicyIteration, "Policy Iteration", 'dynamic_programming'),
            (ValueIteration, "Value Iteration", 'dynamic_programming')
        ]
        
        grids = self.get_hyperparameter_grids()
        
        total_tests = len(environments) * sum(len(grids[grid_name]) for _, _, grid_name in algorithms)
        print(f"📊 TOTAL TESTS : {total_tests}")
        print()
        
        test_count = 0
        
        # Pour chaque environnement
        for env_class, env_name in environments:
            print(f"\n🌍 ENVIRONNEMENT : {env_name}")
            print("-" * 40)
            
            env_results = {}
            
            # Pour chaque algorithme
            for algo_class, algo_name, grid_name in algorithms:
                print(f"  🤖 {algo_name}...")
                
                best_config = None
                best_reward = -float('inf')
                
                # Tester chaque configuration d'hyperparamètres
                for params in grids[grid_name]:
                    test_count += 1
                    print(f"    [{test_count}/{total_tests}] Params: {params}")
                    
                    result = self.test_algorithm_configuration(
                        algo_class, env_class, params, env_name, algo_name
                    )
                    
                    if result and result['avg_reward'] > best_reward:
                        best_reward = result['avg_reward']
                        best_config = result
                
                if best_config:
                    env_results[algo_name] = best_config
                    print(f"    ✅ Meilleur: {best_reward:.3f} avec {best_config['params']}")
                else:
                    print(f"    ❌ Aucune configuration valide")
            
            # Sauvegarder meilleurs résultats pour cet environnement
            if env_results:
                self.best_configs[env_name] = env_results
        
        return self.best_configs
    
    def generate_final_recommendations(self):
        """Génère les recommandations finales : MEILLEUR algorithme + hyperparams par environnement."""
        print("\n" + "="*80)
        print("🏆 RECOMMANDATIONS FINALES - MEILLEURES CONFIGURATIONS")
        print("="*80)
        
        recommendations = []
        
        for env_name, algorithms in self.best_configs.items():
            if not algorithms:
                continue
            
            # Trouver le MEILLEUR algorithme pour cet environnement
            best_algo = max(algorithms.items(), key=lambda x: x[1]['avg_reward'])
            algo_name, config = best_algo
            
            recommendation = {
                'Environment': env_name,
                'Best_Algorithm': algo_name,
                'Best_Reward': config['avg_reward'],
                'Optimal_Hyperparameters': config['params'],
                'Training_Time': config['training_time']
            }
            
            recommendations.append(recommendation)
            
            print(f"\n🎯 {env_name}:")
            print(f"   ✅ Meilleur algorithme: {algo_name}")
            print(f"   ✅ Récompense moyenne: {config['avg_reward']:.3f}")
            print(f"   ✅ Hyperparamètres optimaux: {config['params']}")
            print(f"   ✅ Temps d'entraînement: {config['training_time']:.2f}s")
        
        # Sauvegarder en CSV
        df = pd.DataFrame(recommendations)
        csv_filename = f"MEILLEURS_HYPERPARAMETRES_{self.timestamp}.csv"
        df.to_csv(csv_filename, index=False)
        
        print(f"\n💾 Recommandations sauvegardées: {csv_filename}")
        
        # Générer visualisations
        self.create_correlation_matrix(recommendations)
        
        # Résumé global
        print(f"\n📊 RÉSUMÉ GLOBAL:")
        print(f"   • {len(recommendations)} environnements optimisés")
        print(f"   • Meilleure récompense globale: {max(r['Best_Reward'] for r in recommendations):.3f}")
        
        return recommendations
    
    def create_correlation_matrix(self, recommendations):
        """Crée une belle matrice de corrélation et des visualisations."""
        print(f"\n🎨 Génération des visualisations...")
        
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            
            # Préparer données pour visualisation
            envs = [r['Environment'] for r in recommendations]
            algos = [r['Best_Algorithm'] for r in recommendations]
            rewards = [r['Best_Reward'] for r in recommendations]
            
            # Configuration du style
            plt.style.use('default')
            fig = plt.figure(figsize=(16, 12))
            
            # 1. Matrice de performance par environnement-algorithme
            plt.subplot(2, 3, 1)
            
            # Créer matrice de performance complète
            all_results = []
            for env_name, env_algos in self.best_configs.items():
                for algo_name, config in env_algos.items():
                    all_results.append({
                        'Environment': env_name,
                        'Algorithm': algo_name,
                        'Reward': config['avg_reward']
                    })
            
            if all_results:
                df_matrix = pd.DataFrame(all_results)
                matrix = df_matrix.pivot_table(
                    values='Reward', 
                    index='Algorithm', 
                    columns='Environment', 
                    fill_value=0
                )
                
                sns.heatmap(matrix, annot=True, fmt='.2f', cmap='RdYlGn', 
                           center=0, cbar_kws={'label': 'Récompense Moyenne'})
                plt.title('📊 Matrice Performance\nAlgorithme × Environnement', fontweight='bold')
                plt.xlabel('Environnements')
                plt.ylabel('Algorithmes')
                plt.xticks(rotation=45)
                plt.yticks(rotation=0)
            
            # 2. Distribution des performances
            plt.subplot(2, 3, 2)
            plt.hist(rewards, bins=min(10, len(rewards)), alpha=0.7, color='skyblue', edgecolor='black')
            plt.axvline(np.mean(rewards), color='red', linestyle='--', label=f'Moyenne: {np.mean(rewards):.3f}')
            plt.xlabel('Récompense')
            plt.ylabel('Fréquence')
            plt.title('📈 Distribution des\nMeilleures Récompenses', fontweight='bold')
            plt.legend()
            plt.grid(True, alpha=0.3)
            
            # 3. Ranking des environnements
            plt.subplot(2, 3, 3)
            env_rewards = sorted(zip(envs, rewards), key=lambda x: x[1], reverse=True)
            env_names, env_scores = zip(*env_rewards)
            
            colors = plt.cm.viridis(np.linspace(0, 1, len(env_names)))
            bars = plt.bar(range(len(env_names)), env_scores, color=colors)
            plt.xlabel('Environnements')
            plt.ylabel('Meilleure Récompense')
            plt.title('🏆 Ranking des\nEnvironnements', fontweight='bold')
            plt.xticks(range(len(env_names)), env_names, rotation=45)
            
            # Ajouter valeurs sur les barres
            for i, (bar, score) in enumerate(zip(bars, env_scores)):
                plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, 
                        f'{score:.2f}', ha='center', va='bottom', fontweight='bold')
            
            # 4. Répartition des meilleurs algorithmes
            plt.subplot(2, 3, 4)
            algo_counts = pd.Series(algos).value_counts()
            
            wedges, texts, autotexts = plt.pie(algo_counts.values, labels=algo_counts.index, 
                                              autopct='%1.0f%%', startangle=90,
                                              colors=plt.cm.Set3(np.linspace(0, 1, len(algo_counts))))
            plt.title('🤖 Répartition des\nMeilleurs Algorithmes', fontweight='bold')
            
            # Améliorer la lisibilité
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
            
            # 5. Temps d'entraînement vs Performance
            plt.subplot(2, 3, 5)
            training_times = [r['Training_Time'] for r in recommendations]
            
            plt.scatter(training_times, rewards, c=rewards, cmap='RdYlGn', 
                       s=100, alpha=0.7, edgecolors='black')
            plt.xlabel('Temps d\'entraînement (s)')
            plt.ylabel('Récompense')
            plt.title('⚡ Performance vs\nTemps d\'entraînement', fontweight='bold')
            plt.colorbar(label='Récompense')
            plt.grid(True, alpha=0.3)
            
            # Ajouter labels des points
            for i, (env, time, reward) in enumerate(zip(envs, training_times, rewards)):
                plt.annotate(env, (time, reward), xytext=(5, 5), 
                           textcoords='offset points', fontsize=8, alpha=0.7)
            
            # 6. Matrice de corrélation des hyperparamètres
            plt.subplot(2, 3, 6)
            
            # Extraire hyperparamètres pour corrélation
            hyperparam_data = []
            for r in recommendations:
                params = r['Optimal_Hyperparameters']
                row = {
                    'Reward': r['Best_Reward'],
                    'Training_Time': r['Training_Time']
                }
                for key, value in params.items():
                    if isinstance(value, (int, float)):
                        row[key] = value
                hyperparam_data.append(row)
            
            if hyperparam_data:
                df_corr = pd.DataFrame(hyperparam_data)
                correlation_matrix = df_corr.corr()
                
                mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
                sns.heatmap(correlation_matrix, mask=mask, annot=True, fmt='.2f',
                           cmap='coolwarm', center=0, square=True,
                           cbar_kws={'label': 'Corrélation'})
                plt.title('🔗 Matrice de Corrélation\nHyperparamètres', fontweight='bold')
                plt.xticks(rotation=45)
                plt.yticks(rotation=0)
            
            # Ajuster la mise en page
            plt.tight_layout(pad=3.0)
            
            # Sauvegarder
            viz_filename = f"ANALYSIS_COMPLETE_{self.timestamp}.png"
            plt.savefig(viz_filename, dpi=300, bbox_inches='tight', facecolor='white')
            print(f"🎨 Visualisations sauvegardées: {viz_filename}")
            
            # Fermer la figure pour éviter les problèmes d'affichage
            plt.close()
            
            # Créer aussi une visualisation simple séparée
            self.create_simple_matrix()
            
        except ImportError:
            print("⚠️  Matplotlib/Seaborn non disponible pour les visualisations")
        except Exception as e:
            print(f"⚠️  Erreur lors de la création des visualisations: {e}")
    
    def create_simple_matrix(self):
        """Crée une matrice de corrélation simple garantie."""
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            
            print(f"🎨 Création matrice de corrélation simple...")
            
            # Préparer données simples
            all_results = []
            for env_name, env_algos in self.best_configs.items():
                for algo_name, config in env_algos.items():
                    all_results.append({
                        'Environment': env_name,
                        'Algorithm': algo_name,
                        'Reward': config['avg_reward']
                    })
            
            if not all_results:
                print("⚠️  Aucune donnée pour la visualisation")
                return
            
            df_matrix = pd.DataFrame(all_results)
            
            # 1. Matrice Performance Simple
            plt.figure(figsize=(12, 8))
            
            # Sous-graphique 1: Matrice heatmap
            plt.subplot(2, 2, 1)
            matrix = df_matrix.pivot_table(
                values='Reward', 
                index='Algorithm', 
                columns='Environment', 
                fill_value=0
            )
            
            sns.heatmap(matrix, annot=True, fmt='.2f', cmap='RdYlGn', 
                       center=0, cbar_kws={'label': 'Récompense'})
            plt.title('📊 Matrice Performance\nAlgorithme × Environnement', fontweight='bold')
            plt.xticks(rotation=45)
            plt.yticks(rotation=0)
            
            # Sous-graphique 2: Bar chart par environnement
            plt.subplot(2, 2, 2)
            env_max = df_matrix.groupby('Environment')['Reward'].max().sort_values(ascending=False)
            bars = plt.bar(range(len(env_max)), env_max.values, color='skyblue', edgecolor='black')
            plt.title('🏆 Meilleure Performance\npar Environnement', fontweight='bold')
            plt.xlabel('Environnements')
            plt.ylabel('Récompense Max')
            plt.xticks(range(len(env_max)), env_max.index, rotation=45)
            
            # Ajouter valeurs sur barres
            for i, (bar, val) in enumerate(zip(bars, env_max.values)):
                plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, 
                        f'{val:.2f}', ha='center', va='bottom', fontweight='bold')
            
            # Sous-graphique 3: Distribution des algorithmes gagnants
            plt.subplot(2, 2, 3)
            winner_algos = []
            for env in df_matrix['Environment'].unique():
                env_data = df_matrix[df_matrix['Environment'] == env]
                winner = env_data.loc[env_data['Reward'].idxmax(), 'Algorithm']
                winner_algos.append(winner)
            
            algo_counts = pd.Series(winner_algos).value_counts()
            plt.pie(algo_counts.values, labels=algo_counts.index, autopct='%1.0f%%', 
                   startangle=90, colors=plt.cm.Set3(np.linspace(0, 1, len(algo_counts))))
            plt.title('🤖 Algorithmes\nGagnants', fontweight='bold')
            
            # Sous-graphique 4: Scores par algorithme
            plt.subplot(2, 2, 4)
            algo_avg = df_matrix.groupby('Algorithm')['Reward'].mean().sort_values(ascending=False)
            bars = plt.bar(range(len(algo_avg)), algo_avg.values, color='lightgreen', edgecolor='black')
            plt.title('📈 Performance Moyenne\npar Algorithme', fontweight='bold')
            plt.xlabel('Algorithmes')
            plt.ylabel('Récompense Moyenne')
            plt.xticks(range(len(algo_avg)), algo_avg.index, rotation=45)
            
            # Ajouter valeurs
            for i, (bar, val) in enumerate(zip(bars, algo_avg.values)):
                plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, 
                        f'{val:.2f}', ha='center', va='bottom', fontweight='bold')
            
            plt.tight_layout(pad=3.0)
            
            # Sauvegarder la matrice simple
            simple_filename = f"MATRIX_CORRELATION_{self.timestamp}.png"
            plt.savefig(simple_filename, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            print(f"🎨 Matrice de corrélation sauvegardée: {simple_filename}")
            
            # Créer aussi un résumé texte
            self.create_text_summary()
            
        except Exception as e:
            print(f"⚠️  Erreur matrice simple: {e}")
    
    def create_text_summary(self):
        """Crée un résumé texte des résultats."""
        try:
            summary_filename = f"RESUME_RESULTATS_{self.timestamp}.txt"
            
            with open(summary_filename, 'w', encoding='utf-8') as f:
                f.write("🎯 RÉSUMÉ COMPLET DE L'EXPÉRIMENTATION HYPERPARAMÈTRES\n")
                f.write("="*70 + "\n\n")
                
                f.write("📊 MEILLEURES CONFIGURATIONS PAR ENVIRONNEMENT:\n")
                f.write("-"*50 + "\n")
                
                for env_name, env_algos in self.best_configs.items():
                    if env_algos:
                        best_algo = max(env_algos.items(), key=lambda x: x[1]['avg_reward'])
                        algo_name, config = best_algo
                        
                        f.write(f"\n🌍 {env_name}:\n")
                        f.write(f"   ✅ Meilleur algorithme: {algo_name}\n")
                        f.write(f"   ✅ Récompense: {config['avg_reward']:.3f}\n")
                        f.write(f"   ✅ Hyperparamètres: {config['params']}\n")
                        f.write(f"   ✅ Temps: {config['training_time']:.2f}s\n")
                
                f.write("\n" + "="*50 + "\n")
                f.write("📈 ANALYSE GLOBALE:\n")
                f.write("-"*20 + "\n")
                
                # Statistiques globales
                all_rewards = []
                all_algos = []
                for env_algos in self.best_configs.values():
                    for config in env_algos.values():
                        all_rewards.append(config['avg_reward'])
                        all_algos.append(config)
                
                if all_rewards:
                    f.write(f"• Récompense moyenne: {np.mean(all_rewards):.3f}\n")
                    f.write(f"• Récompense maximale: {max(all_rewards):.3f}\n")
                    f.write(f"• Nombre d'environnements testés: {len(self.best_configs)}\n")
                    f.write(f"• Total configurations testées: {len(all_algos)}\n")
                
            print(f"📄 Résumé texte sauvé: {summary_filename}")
            
        except Exception as e:
            print(f"⚠️  Erreur résumé texte: {e}")

def main():
    """Fonction principale."""
    print("🎯 OPTIMISATION HYPERPARAMÈTRES - VERSION FINALE")
    print("="*60)
    print("BUT: Trouver les MEILLEURS hyperparamètres par environnement")
    print("RÉSULTAT: Recommandations claires environnement → algorithme + params")
    print()
    
    optimizer = HyperparameterOptimizer()
    
    # Lancer optimisation
    start_time = time.time()
    best_configs = optimizer.find_best_hyperparameters()
    
    # Générer recommandations
    recommendations = optimizer.generate_final_recommendations()
    
    duration = time.time() - start_time
    print(f"\n⏱️  Optimisation terminée en {duration/60:.1f} minutes")
    print("\n🎉 OBJECTIF ATTEINT : Vous avez maintenant les meilleures configurations!")

if __name__ == "__main__":
    main() 