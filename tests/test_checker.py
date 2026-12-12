
import unittest
import sys
import os

sys.path.insert(0, os.path.abspath("src"))

from checker import check_file


class TestCodeChecker(unittest.TestCase):

    def test_valid_code(self):
        result = check_file("src/sample.py")
        self.assertTrue(result)

    def test_invalid_code(self):
        result = check_file("src/invalid_sample.py")
        self.assertFalse(result)
    def test_missing_file(self):
        result = check_file("src/not_found.py")
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()
