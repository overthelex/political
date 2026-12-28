# Cost model for bills on AI and work

Goal: score the bills in [../landscape/ai-and-work.md](../landscape/ai-and-work.md) on identical assumptions: people covered, cost of income support and training, revenue of the tax on AI.

Status (2026-12-28): the base layer only. No bill is scored yet and no scenario has been run on real employment data.

## What exists

- `assumptions.toml`: every number that is not read from data. Each block has a `status`; today all behavioural numbers are `placeholder`, chosen to make the code run, not estimates.
- `aiwork/data.py`: loaders for the assumptions, AI exposure by occupation, and the national OEWS employment and wage file (.xlsx read with the standard library).
- `aiwork/scenarios.py`: displacement over time. Displaced workers in an occupation = employment x exposure x scenario intensity, spread over the years by a logistic adoption curve.
- `aiwork/cost.py`: shared cost primitives: expected benefit weeks for an unemployment spell, capped weekly benefit, income support, training, training stipend.
- `tests/`: 13 unit tests.

## Data

- `data/exposure/`: Eloundou et al. (2023) exposure scores, included (MIT licence).
- `data/oews/`: employment and wages by occupation. Not included; download by hand, see the README there.

## Not done yet

- Real OEWS file loaded and checked against published totals.
- Placeholders replaced with sourced values.
- Bill definitions (waits for the primary texts to be checked).
- Scenario runs with ranges; these run on the servers, not on a laptop.

## Tests

```
cd model
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q
```

Python 3.11+ and pytest; no other packages.
