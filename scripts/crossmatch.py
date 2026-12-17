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
