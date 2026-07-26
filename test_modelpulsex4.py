# test_modelpulsex4.py
"""
Tests for ModelPulseX4 module.
"""

import unittest
from modelpulsex4 import ModelPulseX4

class TestModelPulseX4(unittest.TestCase):
    """Test cases for ModelPulseX4 class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ModelPulseX4()
        self.assertIsInstance(instance, ModelPulseX4)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ModelPulseX4()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
