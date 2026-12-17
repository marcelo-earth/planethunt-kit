# planethunt-kit

A free kit to experiment with finding planets in public TESS data with AI. Companion of [planethunt.space](https://planethunt.space).

## Goal

Download public data, find repeating dips, and try hard to prove they are not planets.

## Quick start

[Open the notebook in Colab](https://colab.research.google.com/github/marcelo-earth/planethunt-kit/blob/main/notebooks/first-transit.ipynb), or run it locally with [uv](https://docs.astral.sh/uv/):

    uv run python scripts/search.py "WASP-126"

## Test a signal

    uv run python scripts/checks.py "WASP-126"
    uv run python scripts/crossmatch.py 25155310 3.2888

## Search many stars

Put one target per line in `targets.txt`. Re-running resumes where it stopped.

    uv run python scripts/batch.py targets.txt

## Know what you can miss

    uv run python scripts/inject.py "WASP-126"

## Tests

    uv run python -m unittest discover tests

## What is inside

- `notebooks/`: the starter notebook.
- `scripts/`: search, checks, cross match, batch and injection.
- `prompts/`: prompts for your AI assistant.
- `docs/`: field notes and resources.

## License

MIT. The same kit lives at [planethunt.space/kit](https://planethunt.space/kit).
