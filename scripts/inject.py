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
