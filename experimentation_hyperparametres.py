#!/usr/bin/env python3
"""
Script d'expérimentation systematique des hyperparamètres pour tous les algorithmes RL.
Analyse l'impact d'alpha, gamma, epsilon, episodes sur les performances.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from itertools import product
import pandas as pd
import json
from datetime import datetime

# Import des environnements
from rl_envs.grid_world import GridWorldEnv
from rl_envs.line_world import LineWorldEnv
from rl_envs.monty_hall_level1 import MontyHallLevel1Env
from rl_envs.rock_paper_scissors import RockPaperScissorsEnv

# Import des algorithmes
from rl_algorithms.q_learning import QLearning
from rl_algorithms.sarsa import Sarsa
from rl_algorithms.td_learning import TDLearning
from rl_algorithms.dyna_q import DynaQ
from rl_algorithms.monte_carlo_es import MonteCarloES

class HyperparameterExperimenter:
    """Classe pour expérimenter avec les hyperparamètres des algorithmes RL."""
    
    def __init__(self):
        self.results = []
        
    def evaluate_policy(self, env_class, policy, n_episodes=100):
        """Évalue une politique sur un environnement."""
        total_rewards = []
        success_rate = 0
        
        for _ in range(n_episodes):
            env = env_class() if env_class.__name__ != 'GridWorldEnv' else env_class(shape=(3,3))
            state = env.reset()
            total_reward = 0
            steps = 0
            max_steps = 100
            
            while steps < max_steps:
                if hasattr(env, 'is_terminal') and env.is_terminal(state):
                    if total_reward > 0:  # Considéré comme succès
                        success_rate += 1
                    break
                    
                # Récupérer action depuis la politique
                if state in policy:
                    action = policy[state][0] if isinstance(policy[state], list) else policy[state]
                else:
                    actions = env.get_actions(state)
                    action = actions[0] if actions else None
                    
                if action is None:
                    break
                    
                state, reward, done, *_ = env.step(action)
                total_reward += reward
                steps += 1
                
                if done:
                    if total_reward > 0:
                        success_rate += 1
                    break
                    
            total_rewards.append(total_reward)
            
        avg_reward = np.mean(total_rewards)
        success_rate = success_rate / n_episodes
        return avg_reward, success_rate, np.std(total_rewards)
    
    def test_algorithm_hyperparams(self, algorithm_class, env_class, param_grid, env_name, algo_name):
        """Teste un algorithme avec différents hyperparamètres."""
        print(f"\n🧪 Test {algo_name} sur {env_name}")
        print("="*50)
        
        best_performance = float('-inf')
        best_params = None
        
        for params in param_grid:
            print(f"📊 Test params: {params}")
            
            # Créer environnement
            env = env_class() if env_class.__name__ != 'GridWorldEnv' else env_class(shape=(3,3))
            
            try:
                # Créer agent avec paramètres
                if algo_name == "Dyna-Q":
                    agent = algorithm_class(env, **params, n_planning=20)
                else:
                    agent = algorithm_class(env, **params)
                
                # Apprendre
                history = agent.learn()
                
                # Extraire politique
                if hasattr(agent, 'extract_policy'):
                    policy = agent.extract_policy()
                elif hasattr(agent, 'get_policy_array'):
                    policy = agent.get_policy_array()
                else:
                    # Créer politique depuis Q-table
                    policy = {}
                    if hasattr(agent, 'Q'):
                        for state_action, _ in agent.Q.items():
                            state, action = state_action
                            if state not in policy:
                                policy[state] = action
                                
                # Évaluer politique
                avg_reward, success_rate, std_reward = self.evaluate_policy(env_class, policy)
                
                # Calculer vitesse de convergence
                convergence_speed = len(history) if history else params.get('episodes', 1000)
                
                # Score de performance combiné
                performance_score = avg_reward + success_rate * 2  # Pondération succès
                
                print(f"   Récompense moyenne: {avg_reward:.3f} ± {std_reward:.3f}")
                print(f"   Taux de succès: {success_rate:.2%}")
                print(f"   Convergence: {convergence_speed} épisodes")
                print(f"   Score: {performance_score:.3f}")
                
                # Sauvegarder résultat
                result = {
                    'environment': env_name,
                    'algorithm': algo_name,
                    'avg_reward': avg_reward,
                    'success_rate': success_rate,
                    'std_reward': std_reward,
                    'convergence_speed': convergence_speed,
                    'performance_score': performance_score,
                    **params
                }
                self.results.append(result)
                
                # Suivre meilleur résultat
                if performance_score > best_performance:
                    best_performance = performance_score
                    best_params = params
                    
            except Exception as e:
                print(f"   ❌ Erreur: {e}")
                
        print(f"\n🏆 Meilleurs paramètres: {best_params}")
        print(f"🎯 Meilleur score: {best_performance:.3f}")
        return best_params, best_performance
    
    def run_comprehensive_experiment(self):
        """Lance une expérimentation complète sur tous les algorithmes/environnements."""
        print("🔬 EXPÉRIMENTATION COMPLÈTE DES HYPERPARAMÈTRES")
        print("="*60)
        
        # Définir grilles de paramètres
        alpha_values = [0.01, 0.1, 0.3, 0.5]
        gamma_values = [0.8, 0.9, 0.95, 0.99]
        epsilon_values = [0.01, 0.1, 0.2, 0.3]
        episodes_values = [200, 500, 1000]
        
        # Grille pour algorithmes TD
        td_param_grid = [
            {
                'alpha': alpha,
                'gamma': gamma,
                'epsilon': epsilon,
                'episodes': episodes
            }
            for alpha, gamma, epsilon, episodes in product(
                alpha_values[:2],  # Réduire pour temps d'exécution
                gamma_values[:2],
                epsilon_values[:2],
                episodes_values[:2]
            )
        ]
        
        # Grille pour Monte Carlo (pas d'alpha)
        mc_param_grid = [
            {
                'gamma': gamma,
                'episodes': episodes
            }
            for gamma, episodes in product(
                gamma_values[:2],
                episodes_values[:2]
            )
        ]
        
        # Environnements à tester
        environments = [
            (LineWorldEnv, "LineWorld"),
            (GridWorldEnv, "GridWorld"),
            (MontyHallLevel1Env, "MontyHall"),
            (RockPaperScissorsEnv, "RockPaperScissors")
        ]
        
        # Algorithmes à tester
        algorithms = [
            (QLearning, "Q-Learning", td_param_grid),
            (Sarsa, "SARSA", td_param_grid),
            (TDLearning, "TD-Learning", td_param_grid),
            (DynaQ, "Dyna-Q", td_param_grid),
            (MonteCarloES, "Monte-Carlo-ES", mc_param_grid)
        ]
        
        # Lancer tests
        for env_class, env_name in environments:
            print(f"\n🌍 ENVIRONNEMENT: {env_name}")
            print("-" * 40)
            
            for algo_class, algo_name, param_grid in algorithms:
                try:
                    best_params, best_score = self.test_algorithm_hyperparams(
                        algo_class, env_class, param_grid, env_name, algo_name
                    )
                except Exception as e:
                    print(f"❌ Erreur avec {algo_name}: {e}")
                    
        print("\n✅ Expérimentation terminée!")
        return self.results
    
    def analyze_results(self):
        """Analyse les résultats et génère des visualisations."""
        if not self.results:
            print("❌ Aucun résultat à analyser")
            return
            
        df = pd.DataFrame(self.results)
        
        print("\n📊 ANALYSE DES RÉSULTATS")
        print("="*50)
        
        # Meilleur algorithme par environnement
        print("\n🏆 MEILLEURS ALGORITHMES PAR ENVIRONNEMENT:")
        for env in df['environment'].unique():
            env_data = df[df['environment'] == env]
            best = env_data.loc[env_data['performance_score'].idxmax()]
            print(f"  {env}: {best['algorithm']} (score: {best['performance_score']:.3f})")
            
        # Impact des hyperparamètres
        print("\n📈 IMPACT DES HYPERPARAMÈTRES:")
        
        if 'alpha' in df.columns:
            alpha_impact = df.groupby('alpha')['performance_score'].mean()
            print(f"  Alpha optimal: {alpha_impact.idxmax()} (score: {alpha_impact.max():.3f})")
            
        if 'gamma' in df.columns:
            gamma_impact = df.groupby('gamma')['performance_score'].mean()
            print(f"  Gamma optimal: {gamma_impact.idxmax()} (score: {gamma_impact.max():.3f})")
            
        if 'epsilon' in df.columns:
            epsilon_impact = df.groupby('epsilon')['performance_score'].mean()
            print(f"  Epsilon optimal: {epsilon_impact.idxmax()} (score: {epsilon_impact.max():.3f})")
        
        # Génerer visualisations
        self.create_visualizations(df)
        
        # Sauvegarder résultats
        self.save_results(df)
        
    def create_visualizations(self, df):
        """Crée des visualisations des résultats."""
        plt.style.use('seaborn-v0_8' if 'seaborn-v0_8' in plt.style.available else 'default')
        
        # 1. Heatmap performance par algorithme/environnement
        plt.figure(figsize=(12, 8))
        pivot = df.pivot_table(values='performance_score', 
                              index='algorithm', 
                              columns='environment', 
                              aggfunc='mean')
        
        sns.heatmap(pivot, annot=True, cmap='RdYlGn', fmt='.3f', cbar_kws={'label': 'Score Performance'})
        plt.title('Performance des Algorithmes par Environnement')
        plt.tight_layout()
        plt.savefig('hyperparams_heatmap.png', dpi=300, bbox_inches='tight')
        print("💾 Heatmap sauvée: hyperparams_heatmap.png")
        
        # 2. Impact d'alpha (si disponible)
        if 'alpha' in df.columns:
            plt.figure(figsize=(10, 6))
            alpha_data = df.groupby(['alpha', 'algorithm'])['performance_score'].mean().reset_index()
            
            for algo in alpha_data['algorithm'].unique():
                algo_data = alpha_data[alpha_data['algorithm'] == algo]
                plt.plot(algo_data['alpha'], algo_data['performance_score'], 
                        marker='o', label=algo, linewidth=2)
            
            plt.xlabel('Alpha (Taux d\'apprentissage)')
            plt.ylabel('Score Performance Moyen')
            plt.title('Impact du Taux d\'Apprentissage (Alpha)')
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.savefig('alpha_impact.png', dpi=300, bbox_inches='tight')
            print("💾 Graphique Alpha sauvé: alpha_impact.png")
        
        # 3. Impact de gamma
        if 'gamma' in df.columns:
            plt.figure(figsize=(10, 6))
            gamma_data = df.groupby(['gamma', 'algorithm'])['performance_score'].mean().reset_index()
            
            for algo in gamma_data['algorithm'].unique():
                algo_data = gamma_data[gamma_data['algorithm'] == algo]
                plt.plot(algo_data['gamma'], algo_data['performance_score'], 
                        marker='s', label=algo, linewidth=2)
            
            plt.xlabel('Gamma (Facteur d\'actualisation)')
            plt.ylabel('Score Performance Moyen')
            plt.title('Impact du Facteur d\'Actualisation (Gamma)')
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.savefig('gamma_impact.png', dpi=300, bbox_inches='tight')
            print("💾 Graphique Gamma sauvé: gamma_impact.png")
        
        plt.show()
    
    def save_results(self, df):
        """Sauvegarde les résultats dans différents formats."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # CSV détaillé
        df.to_csv(f'hyperparams_results_{timestamp}.csv', index=False)
        print(f"💾 Résultats détaillés: hyperparams_results_{timestamp}.csv")
        
        # Résumé JSON
        summary = {
            'timestamp': timestamp,
            'total_experiments': len(df),
            'best_overall': {
                'algorithm': df.loc[df['performance_score'].idxmax(), 'algorithm'],
                'environment': df.loc[df['performance_score'].idxmax(), 'environment'],
                'score': float(df['performance_score'].max())
            },
            'best_by_environment': {}
        }
        
        for env in df['environment'].unique():
            env_data = df[df['environment'] == env]
            best = env_data.loc[env_data['performance_score'].idxmax()]
            summary['best_by_environment'][env] = {
                'algorithm': best['algorithm'],
                'score': float(best['performance_score']),
                'params': {k: v for k, v in best.items() 
                          if k in ['alpha', 'gamma', 'epsilon', 'episodes'] and pd.notna(v)}
            }
        
        with open(f'hyperparams_summary_{timestamp}.json', 'w') as f:
            json.dump(summary, f, indent=2)
        print(f"💾 Résumé JSON: hyperparams_summary_{timestamp}.json")

def main():
    """Fonction principale pour lancer l'expérimentation."""
    print("🔬 LANCEMENT DE L'EXPÉRIMENTATION DES HYPERPARAMÈTRES")
    print("="*60)
    print("Cette expérimentation va:")
    print("✅ Tester différentes valeurs d'alpha, gamma, epsilon")
    print("✅ Comparer les performances sur tous les environnements")
    print("✅ Générer des graphiques d'analyse")
    print("✅ Sauvegarder les résultats optimaux")
    print()
    
    experimenter = HyperparameterExperimenter()
    
    # Lancer expérimentation
    results = experimenter.run_comprehensive_experiment()
    
    if results:
        # Analyser résultats
        experimenter.analyze_results()
        
        print("\n🎉 EXPÉRIMENTATION TERMINÉE AVEC SUCCÈS!")
        print("📁 Fichiers générés:")
        print("   - hyperparams_heatmap.png")
        print("   - alpha_impact.png")
        print("   - gamma_impact.png")
        print("   - hyperparams_results_[timestamp].csv")
        print("   - hyperparams_summary_[timestamp].json")
    else:
        print("❌ Aucun résultat généré")

if __name__ == "__main__":
    main() 