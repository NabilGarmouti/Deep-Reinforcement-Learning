class BaseEnv:
    def reset(self): pass
    def step(self, action): pass
    def render(self): pass
    def get_states(self): pass
    def get_actions(self, state): pass
    def is_terminal(self, state): pass
