"""Skrip pembantu untuk menjalankan unittest di folder ini."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

loader = unittest.TestLoader()
suite = loader.discover(os.path.dirname(os.path.abspath(__file__)), pattern="test_*.py")

runner = unittest.TextTestRunner(verbosity=2)
hasil = runner.run(suite)
sys.exit(0 if hasil.wasSuccessful() else 1)
