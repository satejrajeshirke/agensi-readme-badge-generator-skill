import unittest
from scripts.mod import make_badges
class T(unittest.TestCase):
    def test_b(self): self.assertIn("badge.svg", make_badges("demo"))
