import unittest
from rl_envs.line_world import LineWorldEnv
from rl_algorithms.monte_carlo_off_policy import MonteCarloOffPolicy

class TestMonteCarloOffPolicy(unittest.TestCase):
    def test_learn_and_policy(self):
        env = LineWorldEnv(size=5)
        agent = MonteCarloOffPolicy(env, gamma=0.9, epsilon=0.1, episodes=100)
        agent.learn()
        policy = agent.extract_policy()
        self.assertIsInstance(policy, dict)
        self.assertEqual(len(policy), 5)
        for s in range(1, 4):
            self.assertIn(policy[s][0], ['left', 'right'])

if __name__ == '__main__':
    unittest.main() 