import matplotlib.pyplot as plt


def plot_convergence(rewards_history, title="Convergence"):
    """Trace la somme (ou moyenne) des récompenses par épisode.

    Parameters
    ----------
    rewards_history : list or array-like
        Valeurs de récompense (somme ou moyenne) pour chaque épisode.
    title : str
        Titre du graphique.
    """
    if rewards_history is None or len(rewards_history) == 0:
        print("Aucune donnée à tracer dans plot_convergence.")
        return

    plt.figure(figsize=(8, 4))
    plt.plot(rewards_history, label="Reward per episode")
    plt.xlabel("Episode")
    plt.ylabel("Reward")
    plt.title(title)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

# Rendez la fonction accessible globalement pour les notebooks exécutés sans import explicite
import builtins as _bt
_bt.plot_convergence = plot_convergence
