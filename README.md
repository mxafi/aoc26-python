# aoc26-python

Advent of Code 2026 using Python, standard library only.

## Requirements
Have `uv` installed. For example `brew install uv`.

## New day
1. Create `src/aoc26/dayNN.py` with `part1(text)` and `part2(text)`
2. Create `tests/test_dayNN.py` with the example from the puzzle text
3. Save your input to `inputs/dayNN.txt` (gitignored, don't commit)

## Run
```
```
uv run python -m aoc26 NN          # solve day NN with real input
uv run pytest tests/test_dayNN.py  # check against the example
uv run pytest                      # all days
```
```

## Check
```
```
uv run ruff check --fix .
uv run ruff format .
uv run ty check
```
```

## My rules
- Standard library only in solution code
- Example passes before trying the real input
