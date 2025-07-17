#!/usr/bin/env python3
"""
Cellules de code prêtes à copier-coller dans vos notebooks existants
pour enrichir l'expérimentation des hyperparamètres.

USAGE:
1. Copiez les cellules ci-dessous
2. Collez-les à la fin de vos notebooks de comparaison existants
3. Adaptez l'environnement (LineWorldEnv, GridWorldEnv, etc.)
4. Exécutez pour avoir une analyse complète
"""

# =============================================================================
# CELLULE 1: IMPORTS SUPPLÉMENTAIRES POUR L'EXPÉRIMENTATION
# =============================================================================

cellule_imports = '''
# Imports supplémentaires pour l'expérimentation d'hyperparamètres
import pandas as pd
import seaborn as sns
from itertools import product
import time
from collections import defaultdict

# Pour les graphiques
plt.rcParams['figure.figsize'] = (12, 8)
sns.set_palette("husl")
'''

# =============================================================================
# CELLULE 2: FONCTION D'ÉVALUATION DES PERFORMANCES
# =============================================================================

cellule_evaluation = '''
def evaluate_hyperparams(env_class, algorithm_class, param_grid, env_params=None, n_runs=5):
    """
    Évalue systématiquement les hyperparamètres d'un algorithme.
    
    Returns:
        DataFrame avec les résultats de performance
    """
    results = []
    
    for i, params in enumerate(param_grid):
        print(f"🧪 Test {i+1}/{len(param_grid)}: {params}")
        
        # Moyenner sur plusieurs runs pour la stabilité
        run_results = []
        
        for run in range(n_runs):
            # Créer environnement
            if env_params:
                env = env_class(**env_params)
            else:
                env = env_class()
            
            # Créer agent
            agent = algorithm_class(env, **params)
            
            # Mesurer temps d'apprentissage
            start_time = time.time()
            history = agent.learn()
            learning_time = time.time() - start_time
            
            # Extraire politique
            if hasattr(agent, 'extract_policy'):
                policy = agent.extract_policy()
            elif hasattr(agent, 'get_policy_array'):
                policy = agent.get_policy_array()
            else:
                policy = agent.Q
            
            # Évaluer performance
            performance = evaluate_policy_performance(env_class, policy, env_params)
            
            run_results.append({
                'learning_time': learning_time,
                'convergence_episodes': len(history) if history else params.get('episodes', 0),
                'final_reward': performance['avg_reward'],
                'success_rate': performance['success_rate'],
                'stability': performance['std_reward']
            })
        
        # Moyenner les résultats
        avg_results = {key: np.mean([r[key] for r in run_results]) for key in run_results[0].keys()}
        std_results = {key: np.std([r[key] for r in run_results]) for key in run_results[0].keys()}
        
        # Score de performance combiné
        performance_score = (
            avg_results['final_reward'] * 0.4 +
            (1 / max(avg_results['learning_time'], 0.1)) * 0.2 +
            avg_results['success_rate'] * 0.3 +
            (1 / max(avg_results['stability'], 0.1)) * 0.1
        )
        
        result = {
            'performance_score': performance_score,
            **avg_results,
            **{f'{key}_std': std_results[key] for key in std_results},
            **params
        }
        results.append(result)
    
    return pd.DataFrame(results)

def evaluate_policy_performance(env_class, policy, env_params=None, n_episodes=100):
    """Évalue une politique sur un environnement."""
    rewards = []
    successes = 0
    
    for _ in range(n_episodes):
        if env_params:
            env = env_class(**env_params)
        else:
            env = env_class()
            
        state = env.reset()
        total_reward = 0
        steps = 0
        max_steps = 100
        
        while steps < max_steps:
            # Arrêt si état terminal
            if hasattr(env, 'terminal_states') and state in env.terminal_states:
                if total_reward > 0:
                    successes += 1
                break
            
            # Choisir action depuis politique
            if isinstance(policy, dict):
                if state in policy:
                    action = policy[state][0] if isinstance(policy[state], list) else policy[state]
                else:
                    actions = env.get_actions(state)
                    action = actions[0] if actions else None
            else:
                # Pour les politiques sous forme de tableau (Policy/Value Iteration)
                try:
                    action_idx = np.argmax(policy[state]) if hasattr(policy, '__getitem__') else 0
                    actions = env.get_actions(state)
                    action = actions[action_idx] if actions else None
                except:
                    actions = env.get_actions(state)
                    action = actions[0] if actions else None
            
            if action is None:
                break
                
            state, reward, done, *_ = env.step(action)
            total_reward += reward
            steps += 1
            
            if done:
                if total_reward > 0:
                    successes += 1
                break
        
        rewards.append(total_reward)
    
    return {
        'avg_reward': np.mean(rewards),
        'std_reward': np.std(rewards),
        'success_rate': successes / n_episodes
    }
'''

# =============================================================================
# CELLULE 3: DÉFINITION DES GRILLES DE PARAMÈTRES
# =============================================================================

cellule_grilles = '''
# =============================================================================
# GRILLES DE PARAMÈTRES POUR EXPÉRIMENTATION
# =============================================================================

# Pour Q-Learning, SARSA, TD Learning
td_param_grid = list(product(
    [0.01, 0.1, 0.3, 0.5],      # alpha
    [0.8, 0.9, 0.95, 0.99],     # gamma  
    [0.01, 0.1, 0.2, 0.3],      # epsilon
    [200, 500, 1000]            # episodes
))
td_param_grid = [{'alpha': a, 'gamma': g, 'epsilon': e, 'episodes': ep} 
                 for a, g, e, ep in td_param_grid[:16]]  # Limiter pour temps d'exécution

# Pour Monte Carlo (pas d'alpha)
mc_param_grid = list(product(
    [0.8, 0.9, 0.95, 0.99],     # gamma
    [200, 500, 1000]            # episodes
))
mc_param_grid = [{'gamma': g, 'episodes': ep} for g, ep in mc_param_grid]

# Pour Dyna-Q (paramètre planning supplémentaire)
dyna_param_grid = list(product(
    [0.1, 0.3],                 # alpha
    [0.9, 0.95],                # gamma
    [0.1, 0.2],                 # epsilon  
    [200, 500],                 # episodes
    [5, 20, 50]                 # n_planning
))
dyna_param_grid = [{'alpha': a, 'gamma': g, 'epsilon': e, 'episodes': ep, 'n_planning': p} 
                   for a, g, e, ep, p in dyna_param_grid[:12]]

print(f"Grilles définies:")
print(f"  - TD algorithms: {len(td_param_grid)} combinaisons")
print(f"  - Monte Carlo: {len(mc_param_grid)} combinaisons") 
print(f"  - Dyna-Q: {len(dyna_param_grid)} combinaisons")
'''

# =============================================================================
# CELLULE 4: EXPÉRIMENTATION Q-LEARNING (EXEMPLE)
# =============================================================================

cellule_experimentation = '''
# =============================================================================
# EXPÉRIMENTATION SYSTÉMATIQUE - Q-LEARNING
# =============================================================================

print("🚀 LANCEMENT EXPÉRIMENTATION Q-LEARNING")
print("="*50)

# Adapter ces paramètres selon votre environnement
ENV_CLASS = GridWorldEnv  # Changez pour LineWorldEnv, etc.
ENV_PARAMS = {'shape': (3, 3), 'start': (0, 0), 'goal': (2, 2)}  # Adaptez

# Lancer expérimentation
results_qlearning = evaluate_hyperparams(
    env_class=ENV_CLASS,
    algorithm_class=QLearning, 
    param_grid=td_param_grid,
    env_params=ENV_PARAMS,
    n_runs=3  # Réduire si trop long
)

print("✅ Expérimentation terminée!")
print(f"Résultats: {len(results_qlearning)} configurations testées")

# Afficher top 5
print("\\n🏆 TOP 5 CONFIGURATIONS:")
top_configs = results_qlearning.nlargest(5, 'performance_score')
print(top_configs[['alpha', 'gamma', 'epsilon', 'episodes', 'performance_score', 'final_reward']].round(3))
'''

# =============================================================================
# CELLULE 5: VISUALISATIONS DES RÉSULTATS
# =============================================================================

cellule_visualisations = '''
# =============================================================================
# VISUALISATIONS DES RÉSULTATS
# =============================================================================

# 1. Heatmap impact Alpha vs Epsilon
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
pivot_alpha_eps = results_qlearning.pivot_table(
    values='performance_score', 
    index='alpha', 
    columns='epsilon', 
    aggfunc='mean'
)
sns.heatmap(pivot_alpha_eps, annot=True, cmap='RdYlGn', fmt='.2f', cbar_kws={'label': 'Performance'})
plt.title('Impact Alpha vs Epsilon')

# 2. Impact de Gamma
plt.subplot(1, 3, 2)
gamma_impact = results_qlearning.groupby('gamma')['performance_score'].mean().sort_index()
plt.plot(gamma_impact.index, gamma_impact.values, 'bo-', linewidth=2, markersize=8)
plt.xlabel('Gamma')
plt.ylabel('Performance Moyenne')
plt.title('Impact de Gamma')
plt.grid(True, alpha=0.3)

# 3. Trade-off Performance vs Vitesse
plt.subplot(1, 3, 3)
plt.scatter(results_qlearning['learning_time'], results_qlearning['performance_score'], 
           alpha=0.6, s=60, c=results_qlearning['final_reward'], cmap='viridis')
plt.xlabel('Temps d\\'apprentissage (s)')
plt.ylabel('Score Performance')
plt.title('Trade-off Performance vs Vitesse')
plt.colorbar(label='Récompense Finale')

plt.tight_layout()
plt.show()

# 4. Analyse détaillée des meilleurs paramètres
print("\\n📊 ANALYSE DÉTAILLÉE DES HYPERPARAMÈTRES")
print("="*50)

# Impact de chaque paramètre
for param in ['alpha', 'gamma', 'epsilon']:
    if param in results_qlearning.columns:
        impact = results_qlearning.groupby(param)['performance_score'].agg(['mean', 'std']).round(3)
        print(f"\\n{param.upper()} Impact:")
        print(impact)
        
        # Trouver valeur optimale
        best_value = impact['mean'].idxmax()
        print(f"  → Optimal: {param}={best_value} (score: {impact.loc[best_value, 'mean']:.3f})")
'''

# =============================================================================
# CELLULE 6: COMPARAISON MULTI-ALGORITHMES
# =============================================================================

cellule_comparaison = '''
# =============================================================================
# COMPARAISON MULTI-ALGORITHMES SUR HYPERPARAMÈTRES OPTIMAUX
# =============================================================================

# Configuration optimale trouvée pour Q-Learning
best_config = results_qlearning.loc[results_qlearning['performance_score'].idxmax()]
optimal_params = {
    'alpha': best_config['alpha'],
    'gamma': best_config['gamma'], 
    'epsilon': best_config['epsilon'],
    'episodes': int(best_config['episodes'])
}

print("🎯 CONFIGURATION OPTIMALE IDENTIFIÉE:")
print(f"  Alpha: {optimal_params['alpha']}")
print(f"  Gamma: {optimal_params['gamma']}")
print(f"  Epsilon: {optimal_params['epsilon']}")
print(f"  Episodes: {optimal_params['episodes']}")
print(f"  Score: {best_config['performance_score']:.3f}")

# Tester tous les algorithmes avec cette configuration
algorithms = [
    ('Q-Learning', QLearning),
    ('SARSA', Sarsa),
    ('TD-Learning', TDLearning),
    ('Dyna-Q', DynaQ)
]

comparison_results = []

for name, algo_class in algorithms:
    print(f"\\n🧪 Test {name} avec paramètres optimaux...")
    
    # Adapter paramètres selon l'algorithme
    test_params = optimal_params.copy()
    if name == 'Dyna-Q':
        test_params['n_planning'] = 20
    
    try:
        env = ENV_CLASS(**ENV_PARAMS)
        agent = algo_class(env, **test_params)
        
        start_time = time.time()
        history = agent.learn()
        learning_time = time.time() - start_time
        
        # Évaluer performance
        if hasattr(agent, 'extract_policy'):
            policy = agent.extract_policy()
        else:
            policy = agent.Q
            
        performance = evaluate_policy_performance(ENV_CLASS, policy, ENV_PARAMS)
        
        comparison_results.append({
            'Algorithm': name,
            'Final_Reward': performance['avg_reward'],
            'Success_Rate': performance['success_rate'],
            'Learning_Time': learning_time,
            'Convergence': len(history) if history else test_params['episodes'],
            'Stability': performance['std_reward']
        })
        
        print(f"  ✅ Récompense: {performance['avg_reward']:.3f}")
        print(f"  ✅ Succès: {performance['success_rate']:.2%}")
        
    except Exception as e:
        print(f"  ❌ Erreur: {e}")

# Tableau final de comparaison
df_comparison = pd.DataFrame(comparison_results)
print("\\n🏆 COMPARAISON FINALE AVEC HYPERPARAMÈTRES OPTIMAUX:")
print("="*60)
print(df_comparison.round(3))

# Graphique radar des performances
if len(comparison_results) > 1:
    plt.figure(figsize=(10, 6))
    
    metrics = ['Final_Reward', 'Success_Rate', 'Learning_Time', 'Stability']
    x = np.arange(len(metrics))
    width = 0.15
    
    for i, result in enumerate(comparison_results):
        values = [result[metric] for metric in metrics]
        # Normaliser pour comparaison visuelle
        values_norm = np.array(values) / np.max([r[metric] for r in comparison_results for metric in metrics])
        plt.bar(x + i*width, values_norm, width, label=result['Algorithm'])
    
    plt.xlabel('Métriques')
    plt.ylabel('Performance Normalisée')
    plt.title('Comparaison Multi-Algorithmes (Hyperparamètres Optimaux)')
    plt.xticks(x + width*1.5, metrics, rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()
'''

# =============================================================================
# CELLULE 7: RAPPORT DE SYNTHÈSE
# =============================================================================

cellule_synthese = '''
# =============================================================================
# RAPPORT DE SYNTHÈSE DE L'EXPÉRIMENTATION
# =============================================================================

print("📋 RAPPORT DE SYNTHÈSE - EXPÉRIMENTATION HYPERPARAMÈTRES")
print("="*70)

# 1. Configuration optimale globale
print("\\n🎯 CONFIGURATION OPTIMALE IDENTIFIÉE:")
for param, value in optimal_params.items():
    print(f"  {param}: {value}")

# 2. Insights clés
print("\\n🔍 INSIGHTS CLÉS:")
print("  1. Impact d'Alpha:")
alpha_analysis = results_qlearning.groupby('alpha')['performance_score'].mean()
best_alpha = alpha_analysis.idxmax()
print(f"     - Optimal: α = {best_alpha}")
print(f"     - Performance: {alpha_analysis[best_alpha]:.3f}")
if best_alpha <= 0.1:
    print("     - Interprétation: Apprentissage prudent favorisé")
else:
    print("     - Interprétation: Apprentissage agressif favorisé")

print("\\n  2. Impact de Gamma:")
gamma_analysis = results_qlearning.groupby('gamma')['performance_score'].mean()
best_gamma = gamma_analysis.idxmax()
print(f"     - Optimal: γ = {best_gamma}")
print(f"     - Performance: {gamma_analysis[best_gamma]:.3f}")
if best_gamma >= 0.9:
    print("     - Interprétation: Vision long-terme cruciale")
else:
    print("     - Interprétation: Récompenses immédiates privilégiées")

print("\\n  3. Impact d'Epsilon:")
epsilon_analysis = results_qlearning.groupby('epsilon')['performance_score'].mean()
best_epsilon = epsilon_analysis.idxmax()
print(f"     - Optimal: ε = {best_epsilon}")
print(f"     - Performance: {epsilon_analysis[best_epsilon]:.3f}")
if best_epsilon <= 0.1:
    print("     - Interprétation: Exploitation privilégiée")
else:
    print("     - Interprétation: Exploration importante")

# 3. Recommandations
print("\\n💡 RECOMMANDATIONS:")
print("  1. Pour cet environnement, utilisez la configuration optimale identifiée")
print("  2. Ces paramètres peuvent être adaptés pour d'autres environnements")
print("  3. Surveillez le trade-off exploration vs exploitation")
print("  4. Adaptez le nombre d'épisodes selon la complexité")

# 4. Métriques finales
best_result = results_qlearning.loc[results_qlearning['performance_score'].idxmax()]
print("\\n📊 PERFORMANCE FINALE:")
print(f"  Score global: {best_result['performance_score']:.3f}")
print(f"  Récompense moyenne: {best_result['final_reward']:.3f}")
print(f"  Taux de succès: {best_result['success_rate']:.2%}")
print(f"  Stabilité: ±{best_result['stability']:.3f}")
print(f"  Temps d'apprentissage: {best_result['learning_time']:.2f}s")

print("\\n✅ EXPÉRIMENTATION HYPERPARAMÈTRES COMPLÈTE!")
'''

# =============================================================================
# INSTRUCTIONS D'UTILISATION
# =============================================================================

print("🚀 CELLULES PRÊTES POUR VOS NOTEBOOKS!")
print("="*50)
print()
print("📋 INSTRUCTIONS:")
print("1. Copiez chaque cellule ci-dessus dans votre notebook")
print("2. Adaptez ENV_CLASS et ENV_PARAMS pour votre environnement")
print("3. Exécutez séquentiellement pour une analyse complète")
print()
print("🎯 ADAPTATIONS NÉCESSAIRES:")
print("• LineWorld: ENV_CLASS = LineWorldEnv, ENV_PARAMS = {'size': 5}")
print("• GridWorld: ENV_CLASS = GridWorldEnv, ENV_PARAMS = {'shape': (3,3)}")
print("• MontyHall: ENV_CLASS = MontyHallLevel1Env, ENV_PARAMS = {}")
print("• RPS: ENV_CLASS = RockPaperScissorsEnv, ENV_PARAMS = {}")
print()
print("📊 RÉSULTATS GÉNÉRÉS:")
print("✅ Tableaux de performance détaillés")
print("✅ Heatmaps d'impact des hyperparamètres")
print("✅ Graphiques de convergence et trade-offs")
print("✅ Recommandations de configuration optimale")
print("✅ Comparaison multi-algorithmes")
print()
print("💾 Tous les résultats sont dans des DataFrames pandas réutilisables!")

if __name__ == "__main__":
    print("\n🎉 Script d'extension des notebooks prêt!")
    print("Copiez les cellules dans vos notebooks existants.") 