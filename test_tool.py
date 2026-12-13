import unittest
from tool import run


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(str(run(*['1.2.0', '9', '10', 'screenshots', 'privacy'])), 'Missing: notes, tests')

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run(*['1.2.0', '9', '9'])
