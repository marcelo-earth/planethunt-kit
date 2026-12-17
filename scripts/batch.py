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


def done():
    if not OUT.exists():
        return set()
    with OUT.open() as f:
        return {row["target"] for row in csv.DictReader(f) if not row["status"].startswith("error")}


def main():
    targets = [t.strip() for t in Path(sys.argv[1]).read_text().splitlines() if t.strip()]
    seen, new = done(), not OUT.exists()
    with OUT.open("a", newline="") as f:
        writer = csv.DictWriter(f, FIELDS)
        if new:
            writer.writeheader()
        for target in targets:
            if target in seen:
                continue
            try:
                row = run(target)
            except Exception as err:
                row = {"target": target, "status": f"error: {type(err).__name__}"}
            writer.writerow(row)
            f.flush()
            print(row["target"], row["status"])


if __name__ == "__main__":
    main()
