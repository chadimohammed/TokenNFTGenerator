# test_tokennftgenerator.py
"""
Tests for TokenNFTGenerator module.
"""

import unittest
from tokennftgenerator import TokenNFTGenerator

class TestTokenNFTGenerator(unittest.TestCase):
    """Test cases for TokenNFTGenerator class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TokenNFTGenerator()
        self.assertIsInstance(instance, TokenNFTGenerator)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TokenNFTGenerator()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
