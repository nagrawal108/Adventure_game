import unittest
from unittest.mock import patch
import adventure_game

class TestAdventureGame(unittest.TestCase):
    def test_forest_river_path(self):
        with patch('builtins.input', side_effect=['TestHero', 'forest', 'river', 'no']):
            with patch('builtins.print') as mock_print:
                adventure_game.main()
                output = '\n'.join([str(call.args[0]) for call in mock_print.call_args_list])
                self.assertIn('find the treasure', output)

    def test_forest_tree_path(self):
        with patch('builtins.input', side_effect=['TestHero', 'forest', 'tree', 'no']):
            with patch('builtins.print') as mock_print:
                adventure_game.main()
                output = '\n'.join([str(call.args[0]) for call in mock_print.call_args_list])
                self.assertIn('enjoy the beautiful view', output)

    def test_cave_torch_path(self):
        with patch('builtins.input', side_effect=['TestHero', 'cave', 'torch', 'no']):
            with patch('builtins.print') as mock_print:
                adventure_game.main()
                output = '\n'.join([str(call.args[0]) for call in mock_print.call_args_list])
                self.assertIn('find a hidden passage', output)

    def test_cave_dark_path(self):
        with patch('builtins.input', side_effect=['TestHero', 'cave', 'dark', 'no']):
            with patch('builtins.print') as mock_print:
                adventure_game.main()
                output = '\n'.join([str(call.args[0]) for call in mock_print.call_args_list])
                self.assertIn('fall into a pit', output)

    def test_invalid_choices(self):
        with patch('builtins.input', side_effect=['TestHero', 'invalid', 'forest', 'invalid', 'river', 'no']):
            with patch('builtins.print') as mock_print:
                adventure_game.main()
                output = '\n'.join([str(call.args[0]) for call in mock_print.call_args_list])
                self.assertIn('Invalid choice', output)

if __name__ == '__main__':
    unittest.main()
