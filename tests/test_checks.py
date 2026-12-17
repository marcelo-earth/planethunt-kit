import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from checks import event_depths, odd_even_sigma, secondary_depth, transit_numbers

PERIOD, T0, DURATION = 3.0, 1.0, 0.2


def curve(odd=0.01, even=0.01):
    time = np.arange(0, 30, 0.01)
    flux = 1 + np.random.default_rng(1).normal(0, 0.001, len(time))
    numbers, inside = transit_numbers(time, PERIOD, T0, DURATION)
    flux[inside & (numbers % 2 == 0)] -= even
    flux[inside & (numbers % 2 == 1)] -= odd
    return time, flux


class OddEven(unittest.TestCase):
    def test_equal_depths_pass(self):
        self.assertLess(odd_even_sigma(*curve(), PERIOD, T0, DURATION), 3)

    def test_different_depths_fail(self):
        self.assertGreater(odd_even_sigma(*curve(odd=0.02), PERIOD, T0, DURATION), 3)


class Secondary(unittest.TestCase):
    def test_no_secondary(self):
        self.assertAlmostEqual(secondary_depth(*curve(), PERIOD, T0, DURATION), 0, places=2)


class Events(unittest.TestCase):
    def test_every_transit_is_measured(self):
        depths = event_depths(*curve(), PERIOD, T0, DURATION)
        self.assertEqual(len(depths), 10)
        self.assertTrue(all(abs(d - 0.01) < 0.002 for d in depths))


if __name__ == "__main__":
    unittest.main()
