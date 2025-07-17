#!/usr/bin/env python3
"""
Test simple et rapide de l'impact des hyperparamètres.
Montre l'effet d'alpha, gamma, epsilon sur Q-Learning dans GridWorld.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import matplotlib.pyplot as plt
from rl_envs.grid_world import GridWorldEnv
from rl_algorithms.q_learning import QLearning

def test_alpha_impact():
    """Teste l'impact du taux d'apprentissage (alpha)."""
    print("🧪 TEST IMPACT D'ALPHA (Taux d'apprentissage)")
    print("="*50)
    
    alphas = [0.01, 0.1, 0.3, 0.5, 0.7, 0.9]
    results = []
    
    for alpha in alphas:
        print(f"📊 Test alpha = {alpha}")
        
        env = GridWorldEnv(shape=(3, 3))
        agent = QLearning(env, alpha=alpha, gamma=0.9, epsilon=0.1, episodes=500)
        
        # Apprendre et mesurer performance
        history = agent.learn()
        policy = agent.extract_policy()
        
        # Evaluer la politique (test sur 100 épisodes)
        total_rewards = []
        for _ in range(100):
            env_test = GridWorldEnv(shape=(3, 3))
            state = env_test.reset()
            total_reward = 0
            steps = 0
            
            while steps < 50:  # Limite de sécurité
                if state in policy:
                    action = policy[state][0] if isinstance(policy[state], list) else policy[state]
                else:
                    actions = env_test.get_actions(state)
                    action = actions[0] if actions else None
                
                if action is None or state in env_test.terminal_states:
                    break
                    
                state, reward, done, *_ = env_test.step(action)
                total_reward += reward
                steps += 1
                
                if done:
                    break
                    
            total_rewards.append(total_reward)
        
        avg_reward = np.mean(total_rewards)
        results.append((alpha, avg_reward, len(history)))
        print(f"   Récompense moyenne: {avg_reward:.3f}")
        print(f"   Épisodes de convergence: {len(history)}")
    
    # Graphique
    alphas_list, rewards, convergence = zip(*results)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Performance vs Alpha
    ax1.plot(alphas_list, rewards, 'bo-', linewidth=2, markersize=8)
    ax1.set_xlabel('Alpha (Taux d\'apprentissage)')
    ax1.set_ylabel('Récompense Moyenne')
    ax1.set_title('Performance vs Alpha')
    ax1.grid(True, alpha=0.3)
    
    # Convergence vs Alpha
    ax2.plot(alphas_list, convergence, 'ro-', linewidth=2, markersize=8)
    ax2.set_xlabel('Alpha (Taux d\'apprentissage)')
    ax2.set_ylabel('Épisodes de Convergence')
    ax2.set_title('Vitesse de Convergence vs Alpha')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('alpha_impact_simple.png', dpi=300, bbox_inches='tight')
    print("💾 Graphique sauvé: alpha_impact_simple.png")
    plt.show()
    
    return results

def test_gamma_impact():
    """Teste l'impact du facteur d'actualisation (gamma)."""
    print("\n🧪 TEST IMPACT DE GAMMA (Facteur d'actualisation)")
    print("="*50)
    
    gammas = [0.1, 0.3, 0.5, 0.7, 0.9, 0.99]
    results = []
    
    for gamma in gammas:
        print(f"📊 Test gamma = {gamma}")
        
        env = GridWorldEnv(shape=(3, 3))
        agent = QLearning(env, alpha=0.1, gamma=gamma, epsilon=0.1, episodes=500)
        
        # Apprendre et mesurer performance
        history = agent.learn()
        policy = agent.extract_policy()
        
        # Evaluer la politique
        total_rewards = []
        for _ in range(100):
            env_test = GridWorldEnv(shape=(3, 3))
            state = env_test.reset()
            total_reward = 0
            steps = 0
            
            while steps < 50:
                if state in policy:
                    action = policy[state][0] if isinstance(policy[state], list) else policy[state]
                else:
                    actions = env_test.get_actions(state)
                    action = actions[0] if actions else None
                
                if action is None or env_test.is_terminal(state):
                    break
                    
                state, reward, done, *_ = env_test.step(action)
                total_reward += reward
                steps += 1
                
                if done:
                    break
                    
            total_rewards.append(total_reward)
        
        avg_reward = np.mean(total_rewards)
        results.append((gamma, avg_reward, len(history)))
        print(f"   Récompense moyenne: {avg_reward:.3f}")
        print(f"   Épisodes de convergence: {len(history)}")
    
    # Graphique
    gammas_list, rewards, convergence = zip(*results)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Performance vs Gamma
    ax1.plot(gammas_list, rewards, 'go-', linewidth=2, markersize=8)
    ax1.set_xlabel('Gamma (Facteur d\'actualisation)')
    ax1.set_ylabel('Récompense Moyenne')
    ax1.set_title('Performance vs Gamma')
    ax1.grid(True, alpha=0.3)
    
    # Convergence vs Gamma
    ax2.plot(gammas_list, convergence, 'mo-', linewidth=2, markersize=8)
    ax2.set_xlabel('Gamma (Facteur d\'actualisation)')
    ax2.set_ylabel('Épisodes de Convergence')
    ax2.set_title('Vitesse de Convergence vs Gamma')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('gamma_impact_simple.png', dpi=300, bbox_inches='tight')
    print("💾 Graphique sauvé: gamma_impact_simple.png")
    plt.show()
    
    return results

def test_epsilon_impact():
    """Teste l'impact du taux d'exploration (epsilon)."""
    print("\n🧪 TEST IMPACT D'EPSILON (Taux d'exploration)")
    print("="*50)
    
    epsilons = [0.01, 0.05, 0.1, 0.2, 0.3, 0.5]
    results = []
    
    for epsilon in epsilons:
        print(f"📊 Test epsilon = {epsilon}")
        
        env = GridWorldEnv(shape=(3, 3))
        agent = QLearning(env, alpha=0.1, gamma=0.9, epsilon=epsilon, episodes=500)
        
        # Apprendre et mesurer performance
        history = agent.learn()
        policy = agent.extract_policy()
        
        # Evaluer la politique
        total_rewards = []
        for _ in range(100):
            env_test = GridWorldEnv(shape=(3, 3))
            state = env_test.reset()
            total_reward = 0
            steps = 0
            
            while steps < 50:
                if state in policy:
                    action = policy[state][0] if isinstance(policy[state], list) else policy[state]
                else:
                    actions = env_test.get_actions(state)
                    action = actions[0] if actions else None
                
                if action is None or env_test.is_terminal(state):
                    break
                    
                state, reward, done, *_ = env_test.step(action)
                total_reward += reward
                steps += 1
                
                if done:
                    break
                    
            total_rewards.append(total_reward)
        
        avg_reward = np.mean(total_rewards)
        results.append((epsilon, avg_reward, len(history)))
        print(f"   Récompense moyenne: {avg_reward:.3f}")
        print(f"   Épisodes de convergence: {len(history)}")
    
    # Graphique
    epsilons_list, rewards, convergence = zip(*results)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Performance vs Epsilon
    ax1.plot(epsilons_list, rewards, 'co-', linewidth=2, markersize=8)
    ax1.set_xlabel('Epsilon (Taux d\'exploration)')
    ax1.set_ylabel('Récompense Moyenne')
    ax1.set_title('Performance vs Epsilon')
    ax1.grid(True, alpha=0.3)
    
    # Convergence vs Epsilon
    ax2.plot(epsilons_list, convergence, 'yo-', linewidth=2, markersize=8)
    ax2.set_xlabel('Epsilon (Taux d\'exploration)')
    ax2.set_ylabel('Épisodes de Convergence')
    ax2.set_title('Vitesse de Convergence vs Epsilon')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('epsilon_impact_simple.png', dpi=300, bbox_inches='tight')
    print("💾 Graphique sauvé: epsilon_impact_simple.png")
    plt.show()
    
    return results

def create_summary_report(alpha_results, gamma_results, epsilon_results):
    """Crée un rapport de synthèse des résultats."""
    print("\n📋 RAPPORT DE SYNTHÈSE DES HYPERPARAMÈTRES")
    print("="*60)
    
    # Meilleur alpha
    best_alpha = max(alpha_results, key=lambda x: x[1])
    print(f"🏆 MEILLEUR ALPHA: {best_alpha[0]}")
    print(f"   Récompense: {best_alpha[1]:.3f}")
    print(f"   Convergence: {best_alpha[2]} épisodes")
    
    # Meilleur gamma
    best_gamma = max(gamma_results, key=lambda x: x[1])
    print(f"\n🏆 MEILLEUR GAMMA: {best_gamma[0]}")
    print(f"   Récompense: {best_gamma[1]:.3f}")
    print(f"   Convergence: {best_gamma[2]} épisodes")
    
    # Meilleur epsilon
    best_epsilon = max(epsilon_results, key=lambda x: x[1])
    print(f"\n🏆 MEILLEUR EPSILON: {best_epsilon[0]}")
    print(f"   Récompense: {best_epsilon[1]:.3f}")
    print(f"   Convergence: {best_epsilon[2]} épisodes")
    
    # Configuration optimale recommandée
    print(f"\n⚡ CONFIGURATION OPTIMALE RECOMMANDÉE:")
    print(f"   alpha = {best_alpha[0]}")
    print(f"   gamma = {best_gamma[0]}")
    print(f"   epsilon = {best_epsilon[0]}")
    
    # Test de la configuration optimale
    print(f"\n🔬 TEST DE LA CONFIGURATION OPTIMALE:")
    env = GridWorldEnv(shape=(3, 3))
    agent = QLearning(env, alpha=best_alpha[0], gamma=best_gamma[0], 
                     epsilon=best_epsilon[0], episodes=500)
    
    history = agent.learn()
    policy = agent.extract_policy()
    
    # Test performance
    total_rewards = []
    for _ in range(100):
        env_test = GridWorldEnv(shape=(3, 3))
        state = env_test.reset()
        total_reward = 0
        steps = 0
        
        while steps < 50:
            if state in policy:
                action = policy[state][0] if isinstance(policy[state], list) else policy[state]
            else:
                actions = env_test.get_actions(state)
                action = actions[0] if actions else None
            
            if action is None or env_test.is_terminal(state):
                break
                
            state, reward, done, *_ = env_test.step(action)
            total_reward += reward
            steps += 1
            
            if done:
                break
                
        total_rewards.append(total_reward)
    
    optimal_performance = np.mean(total_rewards)
    print(f"   Performance finale: {optimal_performance:.3f}")
    print(f"   Convergence: {len(history)} épisodes")
    
    if optimal_performance > -5:  # Seuil arbitraire pour "bon"
        print("   ✅ Excellent résultat!")
    elif optimal_performance > -10:
        print("   ⚠️  Résultat correct")
    else:
        print("   ❌ Peut être amélioré")

def main():
    """Fonction principale du test d'hyperparamètres."""
    print("🔬 TEST RAPIDE D'IMPACT DES HYPERPARAMÈTRES")
    print("="*60)
    print("Environnement: GridWorld 3x3")
    print("Algorithme: Q-Learning")
    print("Objectif: Identifier les meilleurs hyperparamètres")
    print()
    
    # Tests individuels
    alpha_results = test_alpha_impact()
    gamma_results = test_gamma_impact()
    epsilon_results = test_epsilon_impact()
    
    # Rapport de synthèse
    create_summary_report(alpha_results, gamma_results, epsilon_results)
    
    print("\n🎉 TESTS TERMINÉS!")
    print("📁 Fichiers générés:")
    print("   - alpha_impact_simple.png")
    print("   - gamma_impact_simple.png")
    print("   - epsilon_impact_simple.png")

if __name__ == "__main__":
    main() 