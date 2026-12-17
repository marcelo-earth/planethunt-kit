"""Cheap tests that try to prove a signal is not a planet.

Usage: python scripts/checks.py "WASP-126"
"""
import numpy as np


def transit_numbers(time, period, t0, duration):
    """Orbit number of every point, and which points fall inside a transit."""
    numbers = np.round((time - t0) / period)
    inside = np.abs(time - (t0 + numbers * period)) < duration / 2
    return numbers, inside


def odd_even_sigma(time, flux, period, t0, duration):
    """Above 3 suggests two stars eclipsing at twice the period."""
    numbers, inside = transit_numbers(time, period, t0, duration)
    stats = []
    for parity in (0, 1):
        values = flux[inside & (numbers % 2 == parity)]
        if len(values) < 3:
            return float("nan")
        stats.append((1 - np.mean(values), np.std(values) / np.sqrt(len(values))))
    (a, ea), (b, eb) = stats
    return float(abs(a - b) / np.hypot(ea, eb))


def secondary_depth(time, flux, period, t0, duration):
    """Depth half an orbit after the transit. A clear one suggests a binary."""
    _, inside = transit_numbers(time, period, t0 + period / 2, duration)
    if not inside.any():
        return float("nan")
    return float(1 - np.median(flux[inside]))


def event_depths(time, flux, period, t0, duration, min_points=5):
    """One depth per transit. A few deep events can fake a repeating signal."""
    numbers, inside = transit_numbers(time, period, t0, duration)
    depths = []
    for n in np.unique(numbers[inside]):
        values = flux[inside & (numbers == n)]
        if len(values) >= min_points:
            depths.append(float(1 - np.median(values)))
    return depths


def main():
    import sys

    from search import clean, load, search

    target = sys.argv[1]
    sectors = load(target)
    if sectors is None:
        raise SystemExit(f"No SPOC light curves for {target}")
    lc = clean(sectors)
    _, best = search(lc)
    args = (lc.time.value, np.asarray(lc.flux.value), best["period"], best["t0"], best["duration"])
    depths = event_depths(*args)
    print(f"Period {best['period']:.4f} d")
    print(f"Odd vs even: {odd_even_sigma(*args):.1f} sigma")
    print(f"Half an orbit later: {secondary_depth(*args) * 1e6:.0f} ppm")
    if depths:
        print(f"{len(depths)} transits, {min(depths) * 1e6:.0f} to {max(depths) * 1e6:.0f} ppm")


if __name__ == "__main__":
    main()
