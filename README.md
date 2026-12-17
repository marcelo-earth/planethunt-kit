# planethunt-kit

A free kit to experiment with finding planets in public TESS data with AI. Companion of [planethunt.space](https://planethunt.space).

## Goal

Download public data, find repeating dips, and try hard to prove they are not planets.

## Quick start

[Open the notebook in Colab](https://colab.research.google.com/github/marcelo-earth/planethunt-kit/blob/main/notebooks/first-transit.ipynb), or run it locally with [uv](https://docs.astral.sh/uv/):

    uv run python scripts/search.py "WASP-126"
