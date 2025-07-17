#!/usr/bin/env python3
"""
Module de visualisation amélioré pour l'analyse des performances RL.
Complément au visualizer.py existant avec des fonctionnalités avancées.
"""

import matplotlib.pyplot as plt
import numpy as np
import sys
import os

# Configuration du style pour de plus beaux graphiques
try:
    import seaborn as sns
    plt.style.use('seaborn-v0_8' if 'seaborn-v0_8' in plt.style.available else 'default')
    sns.set_palette("husl")
    HAS_SEABORN = True
except ImportError:
    HAS_SEABORN = False
    plt.style.use('ggplot' if 'ggplot' in plt.style.available else 'default')

def enhanced_plot_convergence(rewards_history, title="Convergence Enhanced", smoothing_window=50, show_raw=True, show_trend=True):
    """
    Trace amélioré de la convergence avec statistiques visuelles.
    """
    if rewards_history is None or len(rewards_history) == 0:
        print("Aucune donnée à tracer.")
        return

    rewards_history = np.array(rewards_history)
    episodes = np.arange(len(rewards_history))
    
    plt.figure(figsize=(12, 6))
    
    # Données brutes (transparentes)
    if show_raw:
        plt.plot(episodes, rewards_history, alpha=0.3, color='lightblue', linewidth=0.5, label="Récompenses brutes")
    
    # Moyenne mobile pour lisser la courbe
    if show_trend and len(rewards_history) >= smoothing_window:
        smoothed = np.convolve(rewards_history, np.ones(smoothing_window)/smoothing_window, mode='valid')
        smoothed_episodes = episodes[smoothing_window-1:]
        plt.plot(smoothed_episodes, smoothed, linewidth=2.5, color='darkblue', label=f"Moyenne mobile ({smoothing_window} épisodes)")
    else:
        plt.plot(episodes, rewards_history, linewidth=2, color='darkblue', label="Récompenses par épisode")
    
    # Ligne de référence à 0
    plt.axhline(y=0, color='black', linestyle='--', alpha=0.5, linewidth=0.5)
    
    # Statistiques affichées
    mean_reward = np.mean(rewards_history)
    final_mean = np.mean(rewards_history[-min(100, len(rewards_history)):])  # Moyenne des 100 derniers
    
    plt.axhline(y=mean_reward, color='red', linestyle=':', alpha=0.7, 
                label=f'Moyenne globale: {mean_reward:.2f}')
    plt.axhline(y=final_mean, color='green', linestyle=':', alpha=0.7, 
                label=f'Moyenne finale: {final_mean:.2f}')
    
    plt.xlabel("Épisode", fontsize=12)
    plt.ylabel("Récompense cumulative", fontsize=12)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.legend(loc='best')
    
    # Ajout d'informations textuelles dans un coin
    info_text = f"Total épisodes: {len(rewards_history)}\n"
    info_text += f"Récompense max: {np.max(rewards_history):.2f}\n"
    info_text += f"Récompense min: {np.min(rewards_history):.2f}\n"
    info_text += f"Écart-type: {np.std(rewards_history):.2f}"
    
    plt.text(0.02, 0.98, info_text, transform=plt.gca().transAxes, 
             verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.tight_layout()
    plt.show()

def plot_multiple_algorithms(algorithms_results, title="Comparaison d'algorithmes", smoothing_window=50):
    """
    Compare les performances de plusieurs algorithmes sur le même graphique.
    """
    plt.figure(figsize=(14, 8))
    
    if HAS_SEABORN:
        colors = sns.color_palette("husl", len(algorithms_results))
    else:
        colors = plt.cm.tab10(np.linspace(0, 1, len(algorithms_results)))
    
    for i, (algo_name, rewards_history) in enumerate(algorithms_results.items()):
        if rewards_history is None or len(rewards_history) == 0:
            continue
            
        rewards_history = np.array(rewards_history)
        episodes = np.arange(len(rewards_history))
        color = colors[i]
        
        # Données brutes (très transparentes)
        plt.plot(episodes, rewards_history, alpha=0.2, color=color, linewidth=0.5)
        
        # Moyenne mobile
        if len(rewards_history) >= smoothing_window:
            smoothed = np.convolve(rewards_history, np.ones(smoothing_window)/smoothing_window, mode='valid')
            smoothed_episodes = episodes[smoothing_window-1:]
            final_performance = np.mean(smoothed[-10:]) if len(smoothed) > 10 else np.mean(smoothed)
            plt.plot(smoothed_episodes, smoothed, linewidth=2.5, color=color, 
                    label=f"{algo_name} (final: {final_performance:.2f})")
        else:
            final_performance = np.mean(rewards_history[-10:]) if len(rewards_history) > 10 else np.mean(rewards_history)
            plt.plot(episodes, rewards_history, linewidth=2, color=color, 
                    label=f"{algo_name} (final: {final_performance:.2f})")
    
    plt.xlabel("Épisode", fontsize=12)
    plt.ylabel("Récompense cumulative", fontsize=12)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.show()

def plot_policy_heatmap(Q_table, env, title="Q-Values Heatmap"):
    """
    Affiche une heatmap des Q-values pour GridWorld.
    """
    if not hasattr(env, 'shape'):
        print("⚠️  La heatmap n'est supportée que pour GridWorld")
        return
        
    # Créer une grille des Q-values maximales pour chaque état
    max_q_values = np.zeros(env.shape)
    
    for i in range(env.shape[0]):
        for j in range(env.shape[1]):
            state = (i, j)
            if state not in env.walls:
                actions = env.get_actions(state)
                if actions:
                    max_q = max([Q_table.get((state, action), 0) for action in actions])
                    max_q_values[i, j] = max_q
                else:
                    max_q_values[i, j] = 0
            else:
                max_q_values[i, j] = np.nan  # Murs
    
    plt.figure(figsize=(8, 6))
    
    # Heatmap
    if HAS_SEABORN:
        mask = np.isnan(max_q_values)
        sns.heatmap(max_q_values, annot=True, fmt='.2f', cmap='RdYlGn', 
                    mask=mask, cbar_kws={'label': 'Q-Value max'})
    else:
        # Version sans seaborn
        im = plt.imshow(max_q_values, cmap='RdYlGn', aspect='equal')
        plt.colorbar(im, label='Q-Value max')
        
        # Annotations manuelles
        for i in range(env.shape[0]):
            for j in range(env.shape[1]):
                if not np.isnan(max_q_values[i, j]):
                    plt.text(j, i, f'{max_q_values[i, j]:.2f}', ha='center', va='center')
    
    # Marquer les états spéciaux
    for i in range(env.shape[0]):
        for j in range(env.shape[1]):
            if (i, j) == env.start:
                plt.text(j+0.5, i+0.5, 'S', ha='center', va='center', 
                        fontsize=16, fontweight='bold', color='blue')
            elif (i, j) == env.goal:
                plt.text(j+0.5, i+0.5, 'G', ha='center', va='center', 
                        fontsize=16, fontweight='bold', color='gold')
            elif (i, j) in env.traps:
                plt.text(j+0.5, i+0.5, 'T', ha='center', va='center', 
                        fontsize=16, fontweight='bold', color='red')
            elif (i, j) in env.walls:
                plt.text(j+0.5, i+0.5, 'X', ha='center', va='center', 
                        fontsize=16, fontweight='bold', color='black')
    
    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel("Colonne")
    plt.ylabel("Ligne")
    plt.tight_layout()
    plt.show()

def plot_environment_overview(env, title="Vue d'ensemble de l'environnement"):
    """
    Affiche des statistiques visuelles sur l'environnement.
    """
    plt.figure(figsize=(12, 4))
    
    # Collecte des statistiques
    stats = {}
    
    try:
        if hasattr(env, 'get_states'):
            states = env.get_states()
            stats['États'] = len(states)
            
            # Analyser les actions par état
            action_counts = []
            for state in states:
                actions = env.get_actions(state)
                action_counts.append(len(actions))
            
            if action_counts:
                stats['Actions/état (moy)'] = round(np.mean(action_counts), 1)
                stats['Actions/état (max)'] = np.max(action_counts)
        
        if hasattr(env, 'shape'):
            stats['Lignes'] = env.shape[0]
            stats['Colonnes'] = env.shape[1]
            stats['Cases totales'] = env.shape[0] * env.shape[1]
            
        if hasattr(env, 'walls'):
            stats['Murs'] = len(env.walls)
            
        if hasattr(env, 'traps'):
            stats['Pièges'] = len(env.traps)
            
        # Environnements secrets
        if hasattr(env, 'num_states'):
            try:
                stats['États (secret)'] = env.num_states()
            except:
                pass
        if hasattr(env, 'num_actions'):
            try:
                stats['Actions (secret)'] = env.num_actions()
            except:
                pass
                
    except Exception as e:
        print(f"⚠️  Erreur lors de la collecte des stats : {e}")
    
    # Affichage sous forme de barres
    if stats:
        keys = list(stats.keys())
        values = list(stats.values())
        
        if HAS_SEABORN:
            colors = sns.color_palette("viridis", len(keys))
        else:
            colors = plt.cm.viridis(np.linspace(0, 1, len(keys)))
        
        bars = plt.bar(range(len(keys)), values, color=colors)
        plt.xticks(range(len(keys)), keys, rotation=45, ha='right')
        plt.ylabel("Valeur")
        plt.title(title, fontsize=14, fontweight='bold')
        
        # Annoter les valeurs sur les barres
        for i, (bar, value) in enumerate(zip(bars, values)):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, 
                    str(value), ha='center', va='bottom', fontweight='bold')
        
        plt.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        plt.show()
    else:
        print("❌ Aucune statistique disponible pour cet environnement")

def quick_performance_summary(rewards_history, algorithm_name="Agent"):
    """
    Résumé textuel rapide des performances.
    """
    if not rewards_history:
        print("❌ Aucune donnée de performance disponible")
        return
    
    rewards_history = np.array(rewards_history)
    
    print(f"\n📊 === RÉSUMÉ PERFORMANCE - {algorithm_name.upper()} ===")
    print(f"🎯 Épisodes totaux : {len(rewards_history)}")
    print(f"🏆 Récompense maximale : {np.max(rewards_history):.2f}")
    print(f"😞 Récompense minimale : {np.min(rewards_history):.2f}")
    print(f"📈 Récompense moyenne : {np.mean(rewards_history):.2f}")
    print(f"📊 Écart-type : {np.std(rewards_history):.2f}")
    
    # Performance finale (100 derniers épisodes)
    final_episodes = min(100, len(rewards_history))
    final_performance = np.mean(rewards_history[-final_episodes:])
    print(f"🎯 Performance finale ({final_episodes} derniers) : {final_performance:.2f}")
    
    # Tendance
    if len(rewards_history) > 10:
        first_tenth = np.mean(rewards_history[:len(rewards_history)//10])
        last_tenth = np.mean(rewards_history[-len(rewards_history)//10:])
        improvement = last_tenth - first_tenth
        print(f"📈 Amélioration (début vs fin) : {improvement:+.2f}")
        
        if improvement > 0:
            print("✅ Apprentissage réussi (amélioration positive)")
        else:
            print("⚠️  Apprentissage questionnable (pas d'amélioration)")
    
    print("=" * 50)

def comprehensive_analysis(agent, env, rewards_history, algorithm_name="Agent"):
    """
    Analyse complète et visuelle d'un agent entraîné.
    """
    print(f"🔍 === ANALYSE COMPLÈTE - {algorithm_name.upper()} ===")
    
    # 1. Résumé textuel
    quick_performance_summary(rewards_history, algorithm_name)
    
    # 2. Courbe de convergence améliorée
    enhanced_plot_convergence(rewards_history, title=f"Convergence - {algorithm_name}")
    
    # 3. Heatmap des Q-values (si applicable)
    if hasattr(agent, 'Q') and hasattr(env, 'shape'):
        plot_policy_heatmap(agent.Q, env, title=f"Q-Values - {algorithm_name}")
    
    # 4. Vue d'ensemble de l'environnement
    plot_environment_overview(env, title=f"Environnement - {algorithm_name}")

if __name__ == "__main__":
    print("📊 Module Enhanced Visualizer")
    print("Fonctions disponibles :")
    print("- enhanced_plot_convergence()")
    print("- plot_multiple_algorithms()")
    print("- plot_policy_heatmap()")
    print("- plot_environment_overview()")
    print("- quick_performance_summary()")
    print("- comprehensive_analysis()") 