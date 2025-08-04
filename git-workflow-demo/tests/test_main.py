"""
Test cases for main.py
"""

import unittest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from main import greet, calculate_sum

class TestMain(unittest.TestCase):
    
    def test_greet(self):
        self.assertEqual(greet("Alice"), "Hello, Alice! Welcome to Git workflow demo.")
    
    def test_calculate_sum(self):
        self.assertEqual(calculate_sum(5, 3), 8)
        self.assertEqual(calculate_sum(-1, 1), 0)

if __name__ == '__main__':
    unittest.main()
