import unittest
from app_mod import detect_rater_drift
class T(unittest.TestCase):
    def test_drift(self):
        self.assertFalse(detect_rater_drift([4.0, 3.0], [4.1, 3.2])['drifted'])
        self.assertTrue(detect_rater_drift([5.0, 5.0], [2.0, 2.0])['drifted'])
if __name__ == '__main__': unittest.main()
