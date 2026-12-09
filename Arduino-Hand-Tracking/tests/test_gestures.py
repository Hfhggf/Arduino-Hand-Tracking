import itertools
import unittest
from gestures import angle, encode


class GestureTests(unittest.TestCase):
    def test_all_led_combinations(self):
        for states in itertools.product((False, True), repeat=5):
            packet = encode(states)
            self.assertEqual(len(packet), 6)
            self.assertEqual(tuple(c == 49 for c in packet[:5]), states)
            self.assertEqual(packet[-1:], b'\n')

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            encode([True])

    def test_angles(self):
        self.assertAlmostEqual(angle((1,0,0),(0,0,0),(-1,0,0)), 180)
        self.assertAlmostEqual(angle((1,0,0),(0,0,0),(0,1,0)), 90)


if __name__ == '__main__':
    unittest.main()
