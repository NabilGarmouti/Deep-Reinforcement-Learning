#!/usr/bin/env python3
"""
Script d'expérimentation COMPLÈTE des hyperparamètres pour TOUS les algorithmes RL.
Génère des CSV détaillés, graphiques et analyses pour optimiser les performances.

VERSION AMÉLIORÉE - TOUS ALGORITHMES + TOUS ENVIRONNEMENTS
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
import time
import warnings
warnings.filterwarnings('ignore')

# Import COMPLET des environnements
from rl_envs.grid_world import GridWorldEnv
from rl_envs.line_world import LineWorldEnv
from rl_envs.monty_hall_level1 import MontyHallLevel1Env
from rl_envs.monty_hall_level2 import MontyHallLevel2Env
from rl_envs.rock_paper_scissors import RockPaperScissorsEnv

# Import COMPLET des algorithmes
from rl_algorithms.q_learning import QLearning
from rl_algorithms.sarsa import Sarsa
from rl_algorithms.td_learning import TDLearning
from rl_algorithms.dyna_q import DynaQ
from rl_algorithms.monte_carlo_es import MonteCarloES
from rl_algorithms.monte_carlo_on_policy import MonteCarloOnPolicy
from rl_algorithms.monte_carlo_off_policy import MonteCarloOffPolicy
from rl_algorithms.policy_iteration import PolicyIteration
from rl_algorithms.value_iteration import ValueIteration

class ComprehensiveHyperparameterExperimenter:
    """Classe pour expérimentation COMPLÈTE et SYSTÉMATIQUE des hyperparamètres."""
    
    def __init__(self):
        self.results = []
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        print("🔬 EXPÉRIMENTATEUR HYPERPARAMÈTRES COMPLET INITIALISÉ")
        print("="*70)
        print("✅ 9 Algorithmes RL incluant Monte Carlo On/Off-Policy")
        print("✅ 5 Environnements classiques testés")
        print("✅ Génération CSV, JSON, graphiques automatique")
        print("✅ Protection anti-crash intégrée")
        print()
        
    def evaluate_policy(self, env_class, policy, n_episodes=50, max_steps=500):
        """Évalue une politique sur un environnement avec protection."""
        total_rewards = []
        success_count = 0
        
        for episode in range(n_episodes):
            try:
                env = env_class() if env_class.__name__ != 'GridWorldEnv' else env_class(shape=(3,3))
                state = env.reset()
                total_reward = 0
                steps = 0
                
                while steps < max_steps:
                    if hasattr(env, 'is_terminal') and env.is_terminal(state):
                        break
                    if hasattr(env, 'done') and env.done:
                        break
                        
                    # Obtenir action de la politique
                    if isinstance(policy, dict):
                        action = policy.get(state, 0)  # Action par défaut
                    elif hasattr(policy, '__getitem__'):
                        try:
                            action = policy[state] if state < len(policy) else 0
                        except:
                            action = 0
                    else:
                        action = 0
                    
                    state, reward, done, _ = env.step(action)
                    total_reward += reward
                    steps += 1
                    
                    if done:
                        break
                
                total_rewards.append(total_reward)
                if total_reward > 0:  # Définition simple de succès
                    success_count += 1
                    
            except Exception as e:
                print(f"⚠️  Erreur évaluation épisode {episode}: {e}")
                total_rewards.append(-999)  # Marqueur d'échec
        
        if not total_rewards:
            return -999, 0, 999, 0
            
        avg_reward = np.mean(total_rewards)
        std_reward = np.std(total_rewards)
        success_rate = success_count / n_episodes
        median_reward = np.median(total_rewards)
        
        return avg_reward, success_rate, std_reward, median_reward
    
    def test_algorithm_on_environment(self, algo_class, env_class, params, env_name, algo_name):
        """Teste un algorithme avec des paramètres sur un environnement."""
        print(f"🧪 Test {algo_name} sur {env_name} avec {params}")
        
        start_time = time.time()
        result = {
            'algorithm': algo_name,
            'environment': env_name,
            'timestamp': self.timestamp,
            **params
        }
        
        try:
            # Créer environnement
            env = env_class() if env_class.__name__ != 'GridWorldEnv' else env_class(shape=(3,3))
            
            # Créer agent avec paramètres
            if algo_name in ["Policy Iteration", "Value Iteration"]:
                agent = algo_class(env, gamma=params.get('gamma', 0.9))
            elif algo_name == "Dyna-Q":
                agent = algo_class(env, **params, n_planning=params.get('n_planning', 50))
            elif "Monte Carlo" in algo_name and algo_name != "Monte Carlo ES":
                # Monte Carlo On/Off-Policy n'ont pas alpha
                mc_params = {k: v for k, v in params.items() if k != 'alpha'}
                agent = algo_class(env, **mc_params)
            else:
                agent = algo_class(env, **params)
            
            # Apprendre avec protection
            try:
                if hasattr(agent, 'learn'):
                    # Les algorithmes utilisent self.episodes défini dans le constructeur
                    history = agent.learn()
                elif hasattr(agent, 'run'):
                    # Pour Policy/Value Iteration
                    agent.run()
                    history = [1.0]  # Convergence immédiate
                else:
                    history = [1.0]  # Pas de méthode d'apprentissage
                    
            except Exception as e:
                print(f"❌ Erreur apprentissage {algo_name}: {e}")
                result.update({
                    'status': 'FAILED_LEARNING',
                    'error': str(e),
                    'avg_reward': -999,
                    'success_rate': 0,
                    'convergence_episodes': 9999,
                    'training_time': time.time() - start_time
                })
                return result
            
            # Extraire politique
            policy = None
            try:
                if hasattr(agent, 'extract_policy'):
                    policy = agent.extract_policy()
                elif hasattr(agent, 'get_policy_array'):
                    policy = agent.get_policy_array()
                elif hasattr(agent, 'policy'):
                    policy = agent.policy
                elif hasattr(agent, 'Q'):
                    # Créer politique depuis Q-table
                    policy = {}
                    for state_action, value in agent.Q.items():
                        if isinstance(state_action, tuple) and len(state_action) == 2:
                            state, action = state_action
                            if state not in policy or agent.Q.get((state, action), -999) > agent.Q.get((state, policy[state]), -999):
                                policy[state] = action
                else:
                    print(f"⚠️  Pas de politique extractible pour {algo_name}")
                    policy = {}
                    
            except Exception as e:
                print(f"⚠️  Erreur extraction politique: {e}")
                policy = {}
            
            # Évaluer politique
            if policy:
                avg_reward, success_rate, std_reward, median_reward = self.evaluate_policy(env_class, policy)
            else:
                avg_reward, success_rate, std_reward, median_reward = -999, 0, 999, -999
            
            # Calculer métriques
            max_episodes = params.get('episodes', 500)
            convergence_episodes = len(history) if history else max_episodes
            training_time = time.time() - start_time
            
            # Score composite
            performance_score = self.calculate_performance_score(
                avg_reward, success_rate, convergence_episodes, max_episodes, std_reward
            )
            
            result.update({
                'status': 'SUCCESS',
                'avg_reward': float(avg_reward),
                'median_reward': float(median_reward),
                'success_rate': float(success_rate),
                'std_reward': float(std_reward),
                'convergence_episodes': int(convergence_episodes),
                'training_time': float(training_time),
                'performance_score': float(performance_score),
                'policy_size': len(policy) if isinstance(policy, dict) else 0
            })
            
            print(f"✅ Succès: Score={performance_score:.3f}, Reward={avg_reward:.3f}, Success={success_rate:.2%}")
            
        except Exception as e:
            print(f"❌ Erreur critique {algo_name} sur {env_name}: {e}")
            result.update({
                'status': 'FAILED_CRITICAL',
                'error': str(e),
                'avg_reward': -999,
                'success_rate': 0,
                'convergence_episodes': 9999,
                'training_time': time.time() - start_time,
                'performance_score': -999
            })
        
        return result
    
    def calculate_performance_score(self, avg_reward, success_rate, convergence_episodes, max_episodes, std_reward):
        """Calcule un score de performance composite."""
        # Normaliser les métriques
        reward_norm = max(0, min(1, (avg_reward + 10) / 20))  # Supposer rewards entre -10 et +10
        success_norm = success_rate
        speed_norm = max(0, min(1, 1 - (convergence_episodes / max_episodes)))
        stability_norm = max(0, min(1, 1 - (std_reward / 10)))  # Supposer std max = 10
        
        # Pondération
        score = (
            reward_norm * 0.4 +
            success_norm * 0.3 +
            speed_norm * 0.2 +
            stability_norm * 0.1
        )
        
        return score
    
    def run_comprehensive_experiment(self):
        """Lance l'expérimentation COMPLÈTE sur TOUS algorithmes et environnements."""
        print("\n🚀 LANCEMENT EXPÉRIMENTATION HYPERPARAMÈTRES COMPLÈTE")
        print("="*70)
        
        # Grilles d'hyperparamètres
        alpha_values = [0.01, 0.05, 0.1, 0.2, 0.5]
        gamma_values = [0.8, 0.9, 0.95, 0.99]
        epsilon_values = [0.01, 0.05, 0.1, 0.15, 0.2]
        episodes_values = [200, 500, 1000]
        
        # Grille TD (avec alpha)
        td_grid = [
            {
                'alpha': alpha,
                'gamma': gamma,
                'epsilon': epsilon,
                'episodes': episodes
            }
            for alpha in alpha_values[:3]  # Limiter pour temps d'exécution
            for gamma in gamma_values[:3]
            for epsilon in epsilon_values[:3]
            for episodes in episodes_values[:2]
        ]
        
        # Grille Monte Carlo (sans alpha)
        mc_grid = [
            {
                'gamma': gamma,
                'epsilon': epsilon,  # Pour exploration si applicable
                'episodes': episodes
            }
            for gamma in gamma_values[:3]
            for epsilon in epsilon_values[:3]
            for episodes in episodes_values[:2]
        ]
        
        # Grille DP (seulement gamma)
        dp_grid = [
            {
                'gamma': gamma,
                'episodes': 100  # DP converge vite
            }
            for gamma in gamma_values
        ]
        
        # Environnements à tester
        environments = [
            (LineWorldEnv, "LineWorld"),
            (GridWorldEnv, "GridWorld"),
            (MontyHallLevel1Env, "MontyHall_L1"),
            (MontyHallLevel2Env, "MontyHall_L2"),
            (RockPaperScissorsEnv, "RockPaperScissors")
        ]
        
        # Algorithmes à tester avec grilles appropriées
        algorithms = [
            (QLearning, "Q-Learning", td_grid),
            (Sarsa, "SARSA", td_grid),
            (TDLearning, "TD-Learning", td_grid),
            (DynaQ, "Dyna-Q", [{**params, 'n_planning': 50} for params in td_grid]),
            (MonteCarloES, "Monte Carlo ES", mc_grid),
            (MonteCarloOnPolicy, "Monte Carlo On-Policy", mc_grid),
            (MonteCarloOffPolicy, "Monte Carlo Off-Policy", mc_grid),
            (PolicyIteration, "Policy Iteration", dp_grid),
            (ValueIteration, "Value Iteration", dp_grid)
        ]
        
        total_tests = sum(len(param_grid) for _, _, param_grid in algorithms) * len(environments)
        print(f"📊 Total de tests prévus: {total_tests}")
        print()
        
        test_count = 0
        
        # Lancer tests
        for env_class, env_name in environments:
            print(f"\n🌍 ENVIRONNEMENT: {env_name}")
            print("-" * 50)
            
            for algo_class, algo_name, param_grid in algorithms:
                print(f"\n🤖 Algorithme: {algo_name} ({len(param_grid)} configurations)")
                
                for params in param_grid:
                    test_count += 1
                    print(f"[{test_count}/{total_tests}] ", end="")
                    
                    result = self.test_algorithm_on_environment(
                        algo_class, env_class, params, env_name, algo_name
                    )
                    self.results.append(result)
        
        print(f"\n✅ EXPÉRIMENTATION TERMINÉE! {len(self.results)} résultats collectés")
        return self.results
    
    def save_results_to_csv(self):
        """Sauvegarde les résultats en CSV détaillé."""
        if not self.results:
            print("❌ Aucun résultat à sauvegarder")
            return None
            
        df = pd.DataFrame(self.results)
        csv_filename = f"hyperparams_results_COMPLET_{self.timestamp}.csv"
        df.to_csv(csv_filename, index=False)
        
        print(f"💾 Résultats sauvegardés: {csv_filename}")
        print(f"📊 {len(df)} lignes × {len(df.columns)} colonnes")
        
        return csv_filename, df
    
    def generate_analysis_report(self, df):
        """Génère un rapport d'analyse complet."""
        print("\n📈 GÉNÉRATION DU RAPPORT D'ANALYSE")
        print("="*50)
        
        # Analyse par algorithme
        print("\n🏆 TOP 3 ALGORITHMES (Performance Moyenne):")
        algo_perf = df[df['status'] == 'SUCCESS'].groupby('algorithm')['performance_score'].agg(['mean', 'std', 'count'])
        algo_perf = algo_perf.sort_values('mean', ascending=False)
        
        for i, (algo, stats) in enumerate(algo_perf.head(3).iterrows()):
            print(f"  {i+1}. {algo}: {stats['mean']:.3f} ± {stats['std']:.3f} ({stats['count']} tests)")
        
        # Analyse par environnement
        print("\n🌍 PERFORMANCE PAR ENVIRONNEMENT:")
        env_perf = df[df['status'] == 'SUCCESS'].groupby('environment')['performance_score'].agg(['mean', 'std'])
        
        for env, stats in env_perf.iterrows():
            print(f"  {env}: {stats['mean']:.3f} ± {stats['std']:.3f}")
        
        # Analyse des hyperparamètres
        print("\n⚙️  HYPERPARAMÈTRES OPTIMAUX:")
        if 'alpha' in df.columns:
            alpha_opt = df[df['status'] == 'SUCCESS'].groupby('alpha')['performance_score'].mean()
            print(f"  Alpha optimal: {alpha_opt.idxmax():.3f} (score: {alpha_opt.max():.3f})")
        
        if 'gamma' in df.columns:
            gamma_opt = df[df['status'] == 'SUCCESS'].groupby('gamma')['performance_score'].mean()
            print(f"  Gamma optimal: {gamma_opt.idxmax():.3f} (score: {gamma_opt.max():.3f})")
        
        if 'epsilon' in df.columns:
            epsilon_opt = df[df['status'] == 'SUCCESS'].groupby('epsilon')['performance_score'].mean()
            print(f"  Epsilon optimal: {epsilon_opt.idxmax():.3f} (score: {epsilon_opt.max():.3f})")
        
        # Matrice de recommandations
        print("\n📋 MATRICE DE RECOMMANDATIONS:")
        recommendations = {}
        
        for env in df['environment'].unique():
            env_data = df[(df['environment'] == env) & (df['status'] == 'SUCCESS')]
            if not env_data.empty:
                best_algo = env_data.loc[env_data['performance_score'].idxmax(), 'algorithm']
                best_score = env_data['performance_score'].max()
                recommendations[env] = (best_algo, best_score)
                print(f"  {env}: {best_algo} (score: {best_score:.3f})")
        
        return recommendations
    
    def create_visualizations(self, df):
        """Crée des visualisations des résultats."""
        if df.empty or df[df['status'] == 'SUCCESS'].empty:
            print("❌ Pas assez de données pour visualisations")
            return []
            
        successful_df = df[df['status'] == 'SUCCESS']
        viz_files = []
        
        plt.style.use('default')
        
        # 1. Heatmap Performance par Algorithme/Environnement
        try:
            fig, ax = plt.subplots(figsize=(12, 8))
            pivot_table = successful_df.pivot_table(
                values='performance_score', 
                index='algorithm', 
                columns='environment', 
                aggfunc='mean'
            )
            
            sns.heatmap(pivot_table, annot=True, cmap='RdYlGn', fmt='.3f', ax=ax)
            plt.title('Performance Score par Algorithme et Environnement')
            plt.tight_layout()
            
            heatmap_file = f"performance_heatmap_{self.timestamp}.png"
            plt.savefig(heatmap_file, dpi=300, bbox_inches='tight')
            plt.close()
            viz_files.append(heatmap_file)
            print(f"📊 Heatmap sauvegardée: {heatmap_file}")
            
        except Exception as e:
            print(f"⚠️  Erreur heatmap: {e}")
        
        # 2. Impact des hyperparamètres
        try:
            if 'alpha' in successful_df.columns and len(successful_df['alpha'].unique()) > 1:
                fig, axes = plt.subplots(1, 3, figsize=(15, 5))
                
                # Alpha
                alpha_impact = successful_df.groupby('alpha')['performance_score'].mean()
                axes[0].plot(alpha_impact.index, alpha_impact.values, 'bo-')
                axes[0].set_title('Impact Alpha')
                axes[0].set_xlabel('Alpha')
                axes[0].set_ylabel('Performance Score')
                
                # Gamma
                if 'gamma' in successful_df.columns:
                    gamma_impact = successful_df.groupby('gamma')['performance_score'].mean()
                    axes[1].plot(gamma_impact.index, gamma_impact.values, 'ro-')
                    axes[1].set_title('Impact Gamma')
                    axes[1].set_xlabel('Gamma')
                    axes[1].set_ylabel('Performance Score')
                
                # Epsilon
                if 'epsilon' in successful_df.columns:
                    epsilon_impact = successful_df.groupby('epsilon')['performance_score'].mean()
                    axes[2].plot(epsilon_impact.index, epsilon_impact.values, 'go-')
                    axes[2].set_title('Impact Epsilon')
                    axes[2].set_xlabel('Epsilon')
                    axes[2].set_ylabel('Performance Score')
                
                plt.tight_layout()
                hyperparams_file = f"hyperparams_impact_{self.timestamp}.png"
                plt.savefig(hyperparams_file, dpi=300, bbox_inches='tight')
                plt.close()
                viz_files.append(hyperparams_file)
                print(f"📈 Impact hyperparamètres sauvegardé: {hyperparams_file}")
                
        except Exception as e:
            print(f"⚠️  Erreur graphique hyperparamètres: {e}")
        
        return viz_files
    
    def save_summary_json(self, recommendations):
        """Sauvegarde un résumé JSON avec les meilleures configurations."""
        summary = {
            'experiment_info': {
                'timestamp': self.timestamp,
                'total_tests': len(self.results),
                'successful_tests': len([r for r in self.results if r.get('status') == 'SUCCESS']),
                'failed_tests': len([r for r in self.results if r.get('status') != 'SUCCESS'])
            },
            'best_configurations': recommendations,
            'hyperparameter_insights': {}
        }
        
        # Ajouter insights hyperparamètres si disponibles
        if self.results:
            df = pd.DataFrame(self.results)
            successful_df = df[df['status'] == 'SUCCESS']
            
            if not successful_df.empty:
                if 'alpha' in successful_df.columns:
                    alpha_best = successful_df.groupby('alpha')['performance_score'].mean().idxmax()
                    summary['hyperparameter_insights']['optimal_alpha'] = float(alpha_best)
                
                if 'gamma' in successful_df.columns:
                    gamma_best = successful_df.groupby('gamma')['performance_score'].mean().idxmax()
                    summary['hyperparameter_insights']['optimal_gamma'] = float(gamma_best)
                
                if 'epsilon' in successful_df.columns:
                    epsilon_best = successful_df.groupby('epsilon')['performance_score'].mean().idxmax()
                    summary['hyperparameter_insights']['optimal_epsilon'] = float(epsilon_best)
        
        json_filename = f"hyperparams_summary_COMPLET_{self.timestamp}.json"
        with open(json_filename, 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"📋 Résumé JSON sauvegardé: {json_filename}")
        return json_filename

def main():
    """Fonction principale pour lancer l'expérimentation COMPLÈTE."""
    print("🔬 LANCEMENT EXPÉRIMENTATION HYPERPARAMÈTRES COMPLÈTE")
    print("="*70)
    print("Cette expérimentation va:")
    print("✅ Tester 9 algorithmes RL (Q-Learning, SARSA, TD, Dyna-Q, MC variants, DP)")
    print("✅ Sur 5 environnements (LineWorld, GridWorld, Monty Hall 1&2, RPS)")
    print("✅ Avec grilles complètes d'hyperparamètres")
    print("✅ Générer CSV détaillés, graphiques et résumés JSON")
    print("✅ Protection anti-crash intégrée")
    print()
    
    # Confirmation
    response = input("🚀 Lancer l'expérimentation? (y/N): ")
    if response.lower() != 'y':
        print("❌ Expérimentation annulée")
        return
    
    experimenter = ComprehensiveHyperparameterExperimenter()
    
    # Lancer expérimentation
    start_time = time.time()
    results = experimenter.run_comprehensive_experiment()
    total_time = time.time() - start_time
    
    if results:
        print(f"\n⏱️  Temps total d'expérimentation: {total_time/60:.1f} minutes")
        
        # Sauvegarder CSV
        csv_file, df = experimenter.save_results_to_csv()
        
        # Générer analyse
        recommendations = experimenter.generate_analysis_report(df)
        
        # Créer visualisations
        viz_files = experimenter.create_visualizations(df)
        
        # Sauvegarder résumé JSON
        json_file = experimenter.save_summary_json(recommendations)
        
        print("\n🎉 EXPÉRIMENTATION TERMINÉE AVEC SUCCÈS!")
        print("📁 Fichiers générés:")
        print(f"   - 📊 {csv_file}")
        print(f"   - 📋 {json_file}")
        for viz_file in viz_files:
            print(f"   - 📈 {viz_file}")
        
        print(f"\n📈 Résultats: {len(results)} tests, {len([r for r in results if r.get('status') == 'SUCCESS'])} succès")
        
    else:
        print("❌ Aucun résultat généré")

if __name__ == "__main__":
    main() 