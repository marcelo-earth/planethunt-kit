"""Is this signal already known?

Usage: python scripts/crossmatch.py 25155310 3.2888
"""
import json
import sys
from urllib.parse import urlencode
from urllib.request import urlopen

TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?"


def query(sql):
    with urlopen(TAP + urlencode({"query": sql, "format": "json"}), timeout=60) as r:
        return json.load(r)


def toi_matches(tic):
    return query(f"select toi, tid, pl_orbper from toi where tid={int(tic)}")


def confirmed_matches(tic):
    return query(
        f"select pl_name, pl_orbper from pscomppars where tic_id='TIC {int(tic)}'"
    )


def same_period(a, b, tolerance=0.01):
    """True for the same period, or half or double it."""
    return any(abs(a * k - b) / b < tolerance for k in (0.5, 1, 2))


def main():
    tic, period = int(sys.argv[1]), float(sys.argv[2])
    rows = toi_matches(tic) + confirmed_matches(tic)
    for row in rows:
        known = row.get("pl_orbper")
        flag = "MATCH" if known and same_period(period, known) else "other"
        print(flag, row)
    if not rows:
        print("Not listed. That makes it a signal under review, not a discovery.")


if __name__ == "__main__":
    main()
