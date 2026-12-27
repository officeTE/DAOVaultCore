# test_daovaultcore.py
"""
Tests for DAOVaultCore module.
"""

import unittest
from daovaultcore import DAOVaultCore

class TestDAOVaultCore(unittest.TestCase):
    """Test cases for DAOVaultCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DAOVaultCore()
        self.assertIsInstance(instance, DAOVaultCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DAOVaultCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
