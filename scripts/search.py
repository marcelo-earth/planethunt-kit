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


def search(lc, min_period=0.5, max_period=15.0):
    periods = np.linspace(min_period, max_period, 100_000)
    bls = lc.to_periodogram(
        "bls", period=periods, duration=[0.04, 0.08, 0.12], frequency_factor=1000
    )
    best = {
        "period": float(bls.period_at_max_power.value),
        "t0": float(bls.transit_time_at_max_power.value),
        "duration": float(bls.duration_at_max_power.value),
        "depth": float(bls.depth_at_max_power),
    }
    return bls, best


def plot(lc, best, name):
    Path("plots").mkdir(exist_ok=True)
    folded = lc.fold(period=best["period"], epoch_time=best["t0"])
    ax = folded.scatter()
    folded.bin(time_bin_size=0.01).scatter(ax=ax, color="red")
    ax.set_xlim(-0.5, 0.5)
    path = Path("plots") / f"{name.replace(' ', '_')}.png"
    ax.figure.savefig(path, dpi=120)
    plt.close(ax.figure)
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target")
    ap.add_argument("--sectors", type=int, default=3)
    args = ap.parse_args()
    sectors = load(args.target, args.sectors)
    if sectors is None:
        raise SystemExit(f"No SPOC light curves for {args.target}")
    lc = clean(sectors)
    _, best = search(lc)
    print(f"Period {best['period']:.4f} d, depth {best['depth'] * 1e6:.0f} ppm, "
          f"duration {best['duration'] * 24:.1f} h, t0 {best['t0']:.4f}")
    print(f"Plot saved to {plot(lc, best, args.target)}")


if __name__ == "__main__":
    main()
