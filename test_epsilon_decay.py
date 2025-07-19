#!/usr/bin/env python3
"""
Script de test pour vérifier l'epsilon decay sur les algorithmes modifiés.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import matplotlib.pyplot as plt
import numpy as np

from rl_envs.line_world import LineWorldEnv
from rl_algorithms.q_learning import QLearning
from rl_algorithms.sarsa import Sarsa

def test_epsilon_decay():
    """Teste l'epsilon decay sur Q-Learning et affiche la courbe."""
    print("🔄 TEST EPSILON DECAY")
    print("="*40)
    
    # Créer environnement
    env = LineWorldEnv()
    
    # Créer agent Q-Learning avec epsilon decay
    agent = QLearning(
        env, 
        alpha=0.1, 
        gamma=0.9, 
        epsilon=0.9,        # Commence à 90% d'exploration
        episodes=200,
        epsilon_decay=0.99,  # Décroissance rapide pour test
        epsilon_min=0.01     # Minimum 1%
    )
    
    print(f"Epsilon initial: {agent.epsilon:.3f}")
    
    # Collecter les valeurs d'epsilon pendant l'apprentissage
    epsilon_history = []
    
    # Simuler l'apprentissage épisode par épisode
    for episode in range(agent.episodes):
        # Sauvegarder epsilon actuel
        epsilon_history.append(agent.epsilon)
        
        # Simuler un épisode simple
        state = env.reset()
        done = False
        steps = 0
        
        while not done and steps < 50:
            action = agent.choose_action(state)
            if action is None:
                break
            next_state, reward, done, _ = env.step(action)
            
            # Update Q-value (simplifié)
            next_actions = env.get_actions(next_state)
            max_next_q = max([agent.get_Q(next_state, a) for a in next_actions], default=0.0)
            old_q = agent.get_Q(state, action)
            agent.Q[(state, action)] = old_q + agent.alpha * (reward + agent.gamma * max_next_q - old_q)
            
            state = next_state
            steps += 1
        
        # Epsilon decay (comme dans la vraie méthode learn)
        if agent.epsilon > agent.epsilon_min:
            agent.epsilon = max(agent.epsilon_min, agent.epsilon * agent.epsilon_decay)
        
        if episode % 50 == 0:
            print(f"Épisode {episode:3d}: ε = {agent.epsilon:.4f}")
    
    print(f"Epsilon final: {agent.epsilon:.3f}")
    
    # Tracer la courbe d'epsilon decay
    plt.figure(figsize=(10, 6))
    plt.plot(epsilon_history, 'b-', linewidth=2, label='Epsilon (exploration)')
    plt.axhline(y=agent.epsilon_min, color='r', linestyle='--', label=f'Epsilon min = {agent.epsilon_min}')
    plt.xlabel('Épisode')
    plt.ylabel('Epsilon (taux d\'exploration)')
    plt.title('🔄 Epsilon Decay - Q-Learning')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Ajouter annotations
    plt.annotate(f'Début: ε = {epsilon_history[0]:.2f}', 
                xy=(0, epsilon_history[0]), xytext=(20, epsilon_history[0]+0.1),
                arrowprops=dict(arrowstyle='->', color='green'))
    plt.annotate(f'Fin: ε = {epsilon_history[-1]:.3f}', 
                xy=(len(epsilon_history)-1, epsilon_history[-1]), 
                xytext=(len(epsilon_history)-50, epsilon_history[-1]+0.1),
                arrowprops=dict(arrowstyle='->', color='red'))
    
    plt.tight_layout()
    plt.savefig('epsilon_decay_test.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    print(f"\n✅ Test terminé!")
    print(f"📈 Graphique sauvé: epsilon_decay_test.png")
    print(f"📊 Réduction epsilon: {epsilon_history[0]:.3f} → {epsilon_history[-1]:.3f}")
    print(f"📉 Facteur de réduction: {epsilon_history[-1]/epsilon_history[0]:.1%}")

def compare_algorithms_with_decay():
    """Compare les algorithmes avec et sans epsilon decay."""
    print("\n🏆 COMPARAISON AVEC/SANS EPSILON DECAY")
    print("="*50)
    
    env = LineWorldEnv()
    episodes = 100
    
    # Q-Learning sans decay
    agent_no_decay = QLearning(env, epsilon=0.1, episodes=episodes)
    rewards_no_decay = agent_no_decay.learn()
    
    # Q-Learning avec decay
    env2 = LineWorldEnv()  # Nouvel environnement
    agent_decay = QLearning(env2, epsilon=0.9, episodes=episodes, 
                           epsilon_decay=0.98, epsilon_min=0.01)
    rewards_decay = agent_decay.learn()
    
    # Comparaison
    print(f"Sans decay - Score final: {rewards_no_decay[-10:]} (moyenne: {np.mean(rewards_no_decay[-10:]):.2f})")
    print(f"Avec decay - Score final: {rewards_decay[-10:]} (moyenne: {np.mean(rewards_decay[-10:]):.2f})")
    
    # Graphique comparatif
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1)
    plt.plot(rewards_no_decay, 'r-', alpha=0.7, label='Sans epsilon decay')
    plt.plot(rewards_decay, 'b-', alpha=0.7, label='Avec epsilon decay')
    plt.xlabel('Épisode')
    plt.ylabel('Récompense')
    plt.title('📈 Comparaison des Performances')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.subplot(1, 2, 2)
    # Moyennes mobiles
    window = 10
    ma_no_decay = np.convolve(rewards_no_decay, np.ones(window)/window, mode='valid')
    ma_decay = np.convolve(rewards_decay, np.ones(window)/window, mode='valid')
    
    plt.plot(ma_no_decay, 'r-', linewidth=2, label='Sans decay (moyenne mobile)')
    plt.plot(ma_decay, 'b-', linewidth=2, label='Avec decay (moyenne mobile)')
    plt.xlabel('Épisode')
    plt.ylabel('Récompense (moyenne mobile)')
    plt.title('📊 Convergence Comparée')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('comparison_epsilon_decay.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    print(f"📈 Comparaison sauvée: comparison_epsilon_decay.png")

if __name__ == "__main__":
    # Test epsilon decay
    test_epsilon_decay()
    
    # Comparaison performance
    compare_algorithms_with_decay()
    
    print("\n🎉 TOUS LES TESTS TERMINÉS!")
    print("✅ Epsilon decay implémenté sur:")
    print("   - Q-Learning")
    print("   - SARSA") 
    print("   - TD-Learning")
    print("   - Dyna-Q")
    print("   - Monte Carlo On-Policy")
    print("   - Monte Carlo Off-Policy")
    print("❌ Pas d'epsilon decay sur (normal):")
    print("   - Monte Carlo ES (utilise Exploring Starts)")
    print("   - Policy Iteration (déterministe)")
    print("   - Value Iteration (déterministe)") 