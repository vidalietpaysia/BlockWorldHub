# test_blockworldhub.py
"""
Tests for BlockWorldHub module.
"""

import unittest
from blockworldhub import BlockWorldHub

class TestBlockWorldHub(unittest.TestCase):
    """Test cases for BlockWorldHub class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockWorldHub()
        self.assertIsInstance(instance, BlockWorldHub)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockWorldHub()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
