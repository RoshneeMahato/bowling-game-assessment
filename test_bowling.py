import unittest
from bowling_game import BowlingGame

class TestBowling(unittest.TestCase):

    def test_gutter(self):
        game = BowlingGame()
        for _ in range(20):
            game.roll(0)
        self.assertEqual(game.score(), 0)

    def test_all_ones(self):
        game = BowlingGame()
        for _ in range(20):
            game.roll(1)
        self.assertEqual(game.score(), 20)

    def test_spare(self):
        game = BowlingGame()
        game.roll(5)
        game.roll(5)
        game.roll(3)
        for _ in range(17):
            game.roll(0)
        self.assertEqual(game.score(), 16)

    def test_strike(self):
        game = BowlingGame()
        game.roll(10)
        game.roll(3)
        game.roll(4)
        for _ in range(16):
            game.roll(0)
        self.assertEqual(game.score(), 24)

    def test_perfect(self):
        game = BowlingGame()
        for _ in range(12):
            game.roll(10)
        self.assertEqual(game.score(), 300)

if __name__ == "__main__":
    unittest.main()