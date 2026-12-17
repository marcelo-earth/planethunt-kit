"""Search one star for transits with Box Least Squares.

Usage: python scripts/search.py "WASP-126"
"""
import argparse
from pathlib import Path

import lightkurve as lk
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def load(target, max_sectors=3):
    """SPOC 2 min light curves, or None when the star has none."""
    found = lk.search_lightcurve(target, mission="TESS", author="SPOC", exptime=120)
    if len(found) == 0:
        return None
    return found[:max_sectors].download_all()


def clean(sectors):
    """Flatten sector by sector, so one noisy sector does not distort the rest."""
    return sectors.stitch(
        lambda x: x.remove_nans().normalize().flatten(window_length=901)
    ).remove_outliers(sigma_lower=20, sigma_upper=4)
