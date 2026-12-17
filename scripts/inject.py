"""Measure what your search can miss.

Usage: python scripts/inject.py "WASP-126"
"""
import sys

import numpy as np

from checks import transit_numbers
from search import clean, load, search


def inject(lc, period, t0, duration, depth):
    fake = lc.copy()
    _, inside = transit_numbers(fake.time.value, period, t0, duration)
    fake.flux[inside] = fake.flux[inside] * (1 - depth)
    return fake


def main():
    sectors = load(sys.argv[1])
    if sectors is None:
        raise SystemExit("No SPOC light curves")
    lc = clean(sectors)
    # Mask the strongest real signal, or it outshines every injected one.
    _, real = search(lc)
    _, inside = transit_numbers(lc.time.value, real["period"], real["t0"], real["duration"] * 1.5)
    lc = lc[~inside]
    start = lc.time.value[0]
    for depth in (500e-6, 1000e-6, 3000e-6):
        found = 0
        periods = (2.2, 5.7, 9.3)
        for period in periods:
            _, best = search(inject(lc, period, start + period / 3, 0.1, depth))
            found += abs(best["period"] - period) / period < 0.01
        print(f"{depth * 1e6:.0f} ppm: recovered {found} of {len(periods)}")
    print("The strongest real signal was masked first.")


if __name__ == "__main__":
    main()
