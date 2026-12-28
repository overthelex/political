# Cost model for bills on AI and work

Goal: score the bills in [../landscape/ai-and-work.md](../landscape/ai-and-work.md) on identical assumptions: people covered, cost of income support and training, revenue of the tax on AI.

Status (2026-12-28): the base layer only. No bill is scored yet and no scenario has been run.

## What exists

- `assumptions.toml`: every number that is not read from data or from a bill. Each block has a `status`: `placeholder` (chosen to make the code run), `unverified` (from press or memory) or `sourced`. See "What is sourced now" below.
- `bills/*.toml`: six bills (Wyden, Warner, Kelly, Schatz, Casar, Sanders). Each component names the section it comes from; each file says which primary text it was read from and how closely; parts that cannot be scored yet are listed with the reason.
- `aiwork/data.py`: loaders for assumptions, AI exposure by occupation, and the national OEWS file.
- `aiwork/scenarios.py`: displacement over time = employment x exposure x scenario intensity, spread over the years by a logistic curve.
- `aiwork/cost.py`: unemployment spells, capped weekly benefit, income support, training.
- `aiwork/bills.py`: the tax and spending rules (tiered receipts tax, token tax that rises with unemployment, advertising tax, loss of bonus depreciation, equity fund payout, unemployment-insurance reform and top-up, transition wages, capped income payments) and the side-by-side score.
- `aiwork/report.py`: writes [results/point_estimates.md](results/point_estimates.md).
- `aiwork/observed.py`: observed unemployment-insurance figures from the downloaded data.
- `ranges.toml`, `aiwork/montecarlo.py`, `aiwork/ranges_report.py`: ranges from 197,600 draws of 20 unknown assumptions, written to [results/ranges.md](results/ranges.md). The draws run on a server.
- `tests/`: 29 unit tests.

## Results so far

[results/point_estimates.md](results/point_estimates.md) is illustrative only: one set of placeholder assumptions, partial scoring. Three things already follow from the bill texts and do not depend on the placeholders:

- Kelly's usage tax ($1.10 per million units of 10 kilobytes) is about 0.004% of the sales value of generated text at $10 per million tokens, so that bill's money comes from the advertising tax and the excess-profits tax. The latter falls on two companies, mostly Nvidia, and would move with one company's profits.
- Under Wyden's bill a short course costs the federal budget little or no Transition Wages: 26 weeks of regular benefits come first. Trainees typically start around week 13, so a course of up to 13 weeks fits inside; longer ones, or later starts, need the extra federal weeks.
- Warner's financing is a timing shift (slower write-off), so it raises money in the first years and gives it back later; the bill collects it for 5 years only.

## Data

- `data/exposure/`: Eloundou et al. (2023) exposure scores (MIT licence).
- `data/oews/`: employment and wages by occupation, May 2025: 830 occupations, 155.5 million jobs.
- `data/bls/`: ten monthly labour-market series from the BLS public data API; refresh with `tools/fetch_bls.py`.
- `data/sec/`: revenue, operating income and capital spending of 15 companies, from SEC filings; refresh with `tools/fetch_sec.py`.
- `data/dol/`: unemployment-insurance payments by state, Labor Department report ETA 5159.
- Exposure coverage: 771 occupations match directly; 12 are OEWS groups of detailed codes and take the mean of their parts; 46 "All Other" occupations (2.0 million jobs) are imputed from their broad group; 1 has no score.
- [data/DATA_PLAN.md](data/DATA_PLAN.md): what is still missing and how to get it.

## What is sourced now

- Labour force, unemployment rate, U-4 gap (BLS).
- Benefit level ($499 a week), weeks paid (15.9), share who use up benefits (41%), recipiency (21% to 25%) (Labor Department).
- Job-finding rate of 0.039 a week from mean duration of unemployment; it reproduces weeks paid (16.5 against 15.9) and exhaustion (36% against 41%).

- Scenario size: 3%, 9% and 14% of jobs displaced over ten years (published forecasts; the 9% is known only from press coverage).
- Training: $4,760 per trainee, 20% take-up, 77% completion, start in week 13; training does not speed up finding work.

Sources and their limits: [evidence/README.md](evidence/README.md).

Partly sourced: AI receipts (Anthropic from its prospectus, OpenAI from the press), data-center investment and advertising (company filings).

Still guesses: growth of AI receipts, the year-by-year path of displacement, recipiency after reform.

## Not done yet

- Missing data: see [data/DATA_PLAN.md](data/DATA_PLAN.md).
- The unscored parts of each bill, listed in the results file.
- A line-by-line read of the Warner, Casar and Sanders texts.
- Links between assumptions in the range calculation (fast AI growth and high displacement are drawn independently).

## Tests

```
cd model
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q
```

Python 3.11+ and pytest; no other packages.

## United Kingdom

`uk_assumptions.toml` and `aiwork/uk.py` estimate the Employment Insurance promised in *Hope for Britain*: people covered, cost, training places. Result: [results/uk_employment_insurance.md](results/uk_employment_insurance.md). Rebuild with `python3 -m aiwork.uk`. The number of claimants comes from Jobseeker's Allowance records in `data/uk/`. It shares no formulas with the US model.
