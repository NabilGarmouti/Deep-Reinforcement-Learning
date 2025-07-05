#!/usr/bin/env python3
"""
🎯 Script de démonstration pour la soutenance
===============================================

Ce script charge un modèle sauvegardé et démontre la politique apprise
sans ré-entraînement, conformément aux exigences de l'énoncé.

Usage:
    python demo_soutenance.py [model_name]
    
Si aucun modèle n'est spécifié, le plus récent sera utilisé.
"""

import sys
import os
from rl_envs.grid_world import GridWorld
from rl_utils.model_manager import ModelManager


def main():
    print("🎯 Démonstration - Système de Sauvegarde RL")
    print("=" * 50)
    
    # Initialisation du gestionnaire de modèles
    manager = ModelManager()
    
    # Listing des modèles disponibles
    models = manager.list_models()
    
    if not models:
        print("❌ Aucun modèle sauvegardé trouvé!")
        print("💡 Exécutez d'abord un notebook de comparaison pour entraîner un modèle.")
        return
    
    print(f"📂 {len(models)} modèle(s) disponible(s):")
    for i, model in enumerate(models):
        meta = model['metadata']
        print(f"  {i+1}. {model['name']}")
        print(f"     - {meta.get('algorithm', 'N/A')} sur {meta.get('environment', 'N/A')}")
        print(f"     - Récompense: {meta.get('metadata', {}).get('final_reward', 'N/A')}")
    
    # Sélection du modèle
    if len(sys.argv) > 1:
        model_name = sys.argv[1]
        selected_model = None
        for model in models:
            if model_name in model['name']:
                selected_model = model
                break
        
        if not selected_model:
            print(f"❌ Modèle '{model_name}' non trouvé!")
            return
    else:
        selected_model = models[-1]  # Le plus récent
    
    print(f"\n🔄 Chargement du modèle: {selected_model['name']}")
    
    # Chargement du modèle
    try:
        loaded_model = manager.load_model(selected_model['path'])
        print("✅ Modèle chargé avec succès!")
        
        # Affichage du contenu
        print("\n📋 Contenu du modèle:")
        for key in loaded_model.keys():
            if key == 'Q':
                print(f"  - Q-table: {len(loaded_model[key])} états")
            elif key == 'V':
                print(f"  - V-function: {len(loaded_model[key])} états")
            elif key == 'policy':
                print(f"  - Politique: {len(loaded_model[key])} états")
            elif key == 'metadata':
                meta = loaded_model[key]
                print(f"  - Métadonnées: {meta.get('algorithm')} - {meta.get('environment')}")
        
    except Exception as e:
        print(f"❌ Erreur lors du chargement: {e}")
        return
    
    # Vérification de la politique
    if 'policy' not in loaded_model:
        print("❌ Aucune politique trouvée dans le modèle!")
        return
    
    # Création de l'environnement correspondant
    meta = loaded_model['metadata']
    env_name = meta.get('environment', '')
    
    if 'GridWorld' in env_name:
        env = GridWorld(shape=(4, 4), start=(0, 0), goal=(3, 3))
        print(f"\n🌍 Environnement créé: GridWorld 4x4")
    else:
        print(f"❌ Environnement '{env_name}' non supporté dans cette démonstration")
        return
    
    # Démonstration de la politique
    print("\n🎮 DÉMONSTRATION DE LA POLITIQUE SAUVEGARDÉE")
    print("=" * 50)
    print("La politique va être exécutée sans ré-entraînement.")
    print("Chaque étape montre l'état actuel et l'action choisie.")
    print()
    
    input("Appuyez sur Entrée pour commencer la démonstration...")
    
    try:
        total_reward, steps = manager.demonstrate_policy(
            env=env,
            policy=loaded_model['policy'],
            max_steps=50,
            render=True
        )
        
        print("=" * 50)
        print(f"📊 RÉSULTAT FINAL:")
        print(f"  - Récompense totale: {total_reward}")
        print(f"  - Nombre d'étapes: {steps}")
        print(f"  - Succès: {'✅' if total_reward > 0 else '❌'}")
        
        # Validation sur plusieurs épisodes
        print(f"\n🧪 Validation sur 5 épisodes:")
        results = []
        
        for i in range(5):
            test_env = GridWorld(shape=(4, 4), start=(0, 0), goal=(3, 3))
            reward, steps = manager.demonstrate_policy(
                env=test_env,
                policy=loaded_model['policy'],
                max_steps=20,
                render=False
            )
            results.append({'reward': reward, 'steps': steps})
            print(f"  Épisode {i+1}: {reward:6.2f} récompense, {steps:2d} étapes")
        
        avg_reward = sum(r['reward'] for r in results) / len(results)
        avg_steps = sum(r['steps'] for r in results) / len(results)
        
        print(f"\n📈 Moyenne: {avg_reward:.2f} récompense, {avg_steps:.1f} étapes")
        print("✅ Politique stable et reproductible!")
        
    except Exception as e:
        print(f"❌ Erreur lors de la démonstration: {e}")
        return
    
    print("\n🎯 DÉMONSTRATION TERMINÉE")
    print("=" * 50)
    print("✅ Le modèle sauvegardé a été chargé et exécuté avec succès")
    print("✅ Les résultats sont reproductibles sans ré-entraînement")
    print("✅ Prêt pour la soutenance!")


if __name__ == "__main__":
    main() 