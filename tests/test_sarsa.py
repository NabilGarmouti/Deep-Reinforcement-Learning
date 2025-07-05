import unittest
from rl_envs.line_world import LineWorldEnv
from rl_algorithms.sarsa import Sarsa

class TestSarsa(unittest.TestCase):
    def test_learn_and_policy(self):
        env = LineWorldEnv(size=5)
        agent = Sarsa(env, alpha=0.1, gamma=0.9, epsilon=0.1, episodes=100)
        agent.learn()
        policy = agent.extract_policy()
        self.assertIsInstance(policy, dict)
        self.assertEqual(len(policy), 5)
        # Vérifie que la politique propose une action pour chaque état non terminal
        for s in range(1, 4):
            self.assertIn(policy[s][0], ['left', 'right'])

if __name__ == '__main__':
    unittest.main() 