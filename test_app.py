import unittest
from app import multiply


class TestMultiplication(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(multiply(5, 4), 20)

    def test_zero(self):
        self.assertEqual(multiply(10, 0), 0)


if __name__ == "__main__":
    unittest.main()
