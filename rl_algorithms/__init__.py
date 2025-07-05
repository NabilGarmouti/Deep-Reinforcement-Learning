import builtins as _bt

try:
    from rl_utils.visualizer import plot_convergence as _plot_conv
    _bt.plot_convergence = _plot_conv
except Exception:
    def _dummy_plot(*_args, **_kwargs):
        print("plot_convergence non disponible (import échoué)")
    _bt.plot_convergence = _dummy_plot
