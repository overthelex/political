# Cost model for bills on AI and work

Goal: score the bills in [../landscape/ai-and-work.md](../landscape/ai-and-work.md) on identical assumptions: people covered, cost of income support and training, revenue of the tax on AI.

Status (2026-12-28): the base layer only. No bill is scored yet and no scenario has been run.

## What exists

- `assumptions.toml`: every number that is not read from data or from a bill. Each block has a `status`: `placeholder` (chosen to make the code run), `unverified` (from press or memory) or `sourced`. Today nothing behavioural is `sourced`.
- `bills/*.toml`: six bills (Wyden, Warner, Kelly, Schatz, Casar, Sanders). Each component names the section it comes from; each file says which primary text it was read from and how closely; parts that cannot be scored yet are listed with the reason.
- `aiwork/data.py`: loaders for assumptions, AI exposure by occupation, and the national OEWS file.
- `aiwork/scenarios.py`: displacement over time = employment x exposure x scenario intensity, spread over the years by a logistic curve.
- `aiwork/cost.py`: unemployment spells, capped weekly benefit, income support, training.
- `aiwork/bills.py`: the tax and spending rules (tiered receipts tax, token tax that rises with unemployment, advertising tax, loss of bonus depreciation, equity fund payout, unemployment-insurance reform and top-up, transition wages, capped income payments) and the side-by-side score.
- `aiwork/report.py`: writes [results/point_estimates.md](results/point_estimates.md).
- `tests/`: 21 unit tests.

## Results so far

[results/point_estimates.md](results/point_estimates.md) is illustrative only: one set of placeholder assumptions, partial scoring. Three things already follow from the bill texts and do not depend on the placeholders:

- Kelly's usage tax ($1.10 per million units of 10 kilobytes) is about 0.004% of the sales value of generated text at $10 per million tokens, so nearly all of that bill's scored revenue comes from the 5% advertising tax.
- Under Wyden's bill a short course costs the federal budget no Transition Wages: a 12-week course that starts in week 8 ends inside the 26 weeks of regular benefits. The extra federal weeks matter only for courses longer than about 18 weeks.
- Warner's financing is a timing shift (slower write-off), so it raises money in the first years and gives it back later; the bill collects it for 5 years only.

## Data

- `data/exposure/`: Eloundou et al. (2023) exposure scores, included (MIT licence).
- `data/oews/`: employment and wages by occupation, May 2025, included (public domain). 830 occupations, 155.5 million jobs.
- Joined: 771 occupations (143.8 million jobs, 92%) have an exposure score. 59 occupations (11.7 million jobs) do not, because the two sources use different versions of the occupation codes; they count as zero exposure.

## Not done yet

- Sourced values in place of the placeholders, first of all the growth of AI receipts, which drives every revenue figure.
- Crosswalk for the 59 occupations without an exposure score (largest: home health and personal care aides, 4.3 million).
- The unscored parts of each bill, listed in the results file.
- Bill texts re-read line by line where the file says the summary was used.
- Ranges from many draws of the assumptions; these run on the servers, not on a laptop.

## Tests

```
cd model
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q
```

Python 3.11+ and pytest; no other packages.
