# test_hashvaultchain.py
"""
Tests for HashVaultChain module.
"""

import unittest
from hashvaultchain import HashVaultChain

class TestHashVaultChain(unittest.TestCase):
    """Test cases for HashVaultChain class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = HashVaultChain()
        self.assertIsInstance(instance, HashVaultChain)
        
    def test_run_method(self):
        """Test the run method."""
        instance = HashVaultChain()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
