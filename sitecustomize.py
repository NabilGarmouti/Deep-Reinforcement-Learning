import builtins

#Il permet aux notebooks d'utiliser plot_convergence() facilement

try:
    from rl_utils.visualizer import plot_convergence  # noqa: F401
except Exception:  # pragma: no cover
    def plot_convergence(*_args, **_kwargs):
        print("plot_convergence indisponible – erreur d’import.")

# Injecte dans builtins pour accès global
builtins.plot_convergence = plot_convergence 