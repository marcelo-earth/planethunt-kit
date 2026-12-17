"""Search every star of a text file, one target per line.

Usage: python scripts/batch.py targets.txt
"""
import csv
import sys
from pathlib import Path

from search import clean, load, search

OUT = Path("results.csv")
FIELDS = ["target", "status", "period", "depth", "duration", "t0"]


def run(target):
    sectors = load(target)
    if sectors is None:
        return {"target": target, "status": "no data"}
    _, best = search(clean(sectors))
    return {"target": target, "status": "searched", **best}
