import pickle
import json
import os
from datetime import datetime
import numpy as np


class ModelManager:
    """
    Gestionnaire pour sauvegarder et charger les modèles d'apprentissage par renforcement.
    Permet de sauvegarder les politiques, Q-tables, et fonctions de valeur.
    """
    
    def __init__(self, base_dir="saved_models"):
        self.base_dir = base_dir
        os.makedirs(base_dir, exist_ok=True)
    
    def save_model(self, agent, env_name, algorithm_name, hyperparams=None, metadata=None):
        """
        Sauvegarde un modèle complet avec ses métadonnées.
        
        Parameters:
        -----------
        agent : Agent d'apprentissage
        env_name : str, nom de l'environnement
        algorithm_name : str, nom de l'algorithme
        hyperparams : dict, hyperparamètres utilisés
        metadata : dict, métadonnées supplémentaires
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        model_name = f"{env_name}_{algorithm_name}_{timestamp}"
        model_dir = os.path.join(self.base_dir, model_name)
        os.makedirs(model_dir, exist_ok=True)
        
        # Extraction des données de l'agent
        model_data = {
            'algorithm': algorithm_name,
            'environment': env_name,
            'timestamp': timestamp,
            'hyperparams': hyperparams or {},
            'metadata': metadata or {}
        }
        
        # Sauvegarde de la Q-table si elle existe
        if hasattr(agent, 'Q'):
            with open(os.path.join(model_dir, 'Q_table.pkl'), 'wb') as f:
                pickle.dump(agent.Q, f)
            model_data['has_Q_table'] = True
        
        # Sauvegarde de la fonction de valeur si elle existe
        if hasattr(agent, 'V'):
            with open(os.path.join(model_dir, 'V_function.pkl'), 'wb') as f:
                pickle.dump(agent.V, f)
            model_data['has_V_function'] = True
        
        # Sauvegarde de la politique
        try:
            policy = agent.extract_policy()
            with open(os.path.join(model_dir, 'policy.pkl'), 'wb') as f:
                pickle.dump(policy, f)
            model_data['has_policy'] = True
        except Exception as e:
            print(f"Impossible de sauvegarder la politique: {e}")
        
        # Sauvegarde des métadonnées
        with open(os.path.join(model_dir, 'metadata.json'), 'w') as f:
            json.dump(model_data, f, indent=2, default=str)
        
        print(f"✅ Modèle sauvegardé dans: {model_dir}")
        return model_dir
    
    def load_model(self, model_path):
        """
        Charge un modèle sauvegardé.
        
        Parameters:
        -----------
        model_path : str, chemin vers le dossier du modèle
        
        Returns:
        --------
        dict contenant Q, V, policy et metadata
        """
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Modèle non trouvé: {model_path}")
        
        model = {}
        
        # Chargement des métadonnées
        metadata_path = os.path.join(model_path, 'metadata.json')
        if os.path.exists(metadata_path):
            with open(metadata_path, 'r') as f:
                model['metadata'] = json.load(f)
        
        # Chargement de la Q-table
        q_path = os.path.join(model_path, 'Q_table.pkl')
        if os.path.exists(q_path):
            with open(q_path, 'rb') as f:
                model['Q'] = pickle.load(f)
        
        # Chargement de la fonction de valeur
        v_path = os.path.join(model_path, 'V_function.pkl')
        if os.path.exists(v_path):
            with open(v_path, 'rb') as f:
                model['V'] = pickle.load(f)
        
        # Chargement de la politique
        policy_path = os.path.join(model_path, 'policy.pkl')
        if os.path.exists(policy_path):
            with open(policy_path, 'rb') as f:
                model['policy'] = pickle.load(f)
        
        print(f"✅ Modèle chargé depuis: {model_path}")
        return model
    
    def list_models(self):
        """Liste tous les modèles sauvegardés."""
        models = []
        if not os.path.exists(self.base_dir):
            return models
        
        for model_dir in os.listdir(self.base_dir):
            model_path = os.path.join(self.base_dir, model_dir)
            if os.path.isdir(model_path):
                metadata_path = os.path.join(model_path, 'metadata.json')
                if os.path.exists(metadata_path):
                    with open(metadata_path, 'r') as f:
                        metadata = json.load(f)
                    models.append({
                        'name': model_dir,
                        'path': model_path,
                        'metadata': metadata
                    })
        
        return sorted(models, key=lambda x: x['metadata'].get('timestamp', ''))
    
    def demonstrate_policy(self, env, policy, max_steps=100, render=True):
        """
        Démontre une politique sauvegardée sur un environnement.
        
        Parameters:
        -----------
        env : Environnement
        policy : dict, politique à démontrer
        max_steps : int, nombre maximum de pas
        render : bool, afficher l'environnement
        """
        state = env.reset()
        total_reward = 0
        steps = 0
        
        print("🎮 Démonstration de la politique:")
        if render:
            env.render()
        
        while steps < max_steps:
            # Obtenir l'action selon la politique
            if state in policy:
                action = policy[state][0] if isinstance(policy[state], list) else policy[state]
            else:
                # Action par défaut si l'état n'est pas dans la politique
                actions = env.get_actions(state)
                if not actions:
                    break
                action = actions[0]
            
            print(f"Étape {steps + 1}: État {state} → Action {action}")
            
            # Exécuter l'action
            next_state, reward, done, *_ = env.step(action)
            total_reward += reward
            
            if render:
                env.render()
            
            if done:
                print(f"✅ Épisode terminé en {steps + 1} étapes")
                break
            
            state = next_state
            steps += 1
        
        print(f"📊 Récompense totale: {total_reward}")
        return total_reward, steps


def save_training_results(agent, env_name, algorithm_name, rewards_history, 
                         training_time, hyperparams=None):
    """
    Fonction utilitaire pour sauvegarder les résultats d'entraînement.
    """
    manager = ModelManager()
    
    metadata = {
        'training_time_seconds': training_time,
        'final_reward': rewards_history[-1] if rewards_history else 0,
        'convergence_episodes': len(rewards_history),
        'average_reward_last_100': np.mean(rewards_history[-100:]) if len(rewards_history) >= 100 else np.mean(rewards_history)
    }
    
    return manager.save_model(
        agent=agent,
        env_name=env_name,
        algorithm_name=algorithm_name,
        hyperparams=hyperparams,
        metadata=metadata
    )


def load_and_demonstrate(model_path, env):
    """
    Fonction utilitaire pour charger et démontrer un modèle.
    """
    manager = ModelManager()
    model = manager.load_model(model_path)
    
    if 'policy' in model:
        return manager.demonstrate_policy(env, model['policy'])
    else:
        print("❌ Aucune politique trouvée dans le modèle")
        return None, None 