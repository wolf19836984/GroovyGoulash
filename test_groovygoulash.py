# test_groovygoulash.py
"""
Tests for GroovyGoulash module.
"""

import unittest
from groovygoulash import GroovyGoulash

class TestGroovyGoulash(unittest.TestCase):
    """Test cases for GroovyGoulash class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = GroovyGoulash()
        self.assertIsInstance(instance, GroovyGoulash)
        
    def test_run_method(self):
        """Test the run method."""
        instance = GroovyGoulash()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
