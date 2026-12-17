"""Cheap tests that try to prove a signal is not a planet.

Usage: python scripts/checks.py "WASP-126"
"""
import numpy as np


def transit_numbers(time, period, t0, duration):
    """Orbit number of every point, and which points fall inside a transit."""
    numbers = np.round((time - t0) / period)
    inside = np.abs(time - (t0 + numbers * period)) < duration / 2
    return numbers, inside
