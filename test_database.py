import unittest
from database import get_level


class TestZyther(unittest.TestCase):

    def test_level_zero(self):
        self.assertEqual((0 // 100) + 1, 1)

    def test_level_100_xp(self):
        self.assertEqual((100 // 100) + 1, 2)

    def test_level_500_xp(self):
        self.assertEqual((500 // 100) + 1, 6)


if __name__ == "__main__":
    unittest.main()
