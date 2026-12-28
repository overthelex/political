# Data the model still lacks, and how to get it

Status on 2026-12-28. "Done" means the data is in this folder and the model reads it.

No cloud machine is needed for collection. Every file is small (the largest is 9 MB). The sites that refuse scripted requests (bls.gov files, oui.doleta.gov, dol.gov) refuse them from any address, so a server does not help; they are fetched with a browser. Servers are needed later, for the runs that draw the assumptions many times.

## Done

| Data | Used for | Source | How fetched |
|---|---|---|---|
| Employment and wages, 830 occupations | Who can be displaced, at what wage | BLS OEWS, May 2025 | Browser |
| AI exposure by occupation | Share of tasks exposed | Eloundou et al. 2023 (MIT licence) | GitHub |
| Unemployment rate, U-4, labor force, duration of unemployment, weekly earnings, layoffs | Baseline labour market, job-finding rate | BLS public data API | Script `tools/fetch_bls.py` |
| Benefit weeks, amounts, first and final payments by state | Benefit level, weeks paid, share who use up benefits, recipiency | Labor Department report ETA 5159 | Browser |

## Missing, in order of effect on the results

| # | Data | Why it matters | Source | Route | Effort |
|---|---|---|---|---|---|
| 1 | US receipts of AI companies, by firm, and a range for growth | Drives every revenue figure (Schatz, Casar); now a press figure with a guessed 40% growth | Company filings on SEC EDGAR where public; otherwise published investor figures; analyst ranges | EDGAR API (asks for a contact address in the request header: needs the owner's decision on which address); the rest by reading | 1 day |
| 2 | How much exposure turns into job loss | The scenario intensity (5/15/40%) is a guess and scales everything | Published estimates: CBO, Goldman Sachs, McKinsey, IMF, Brookings, Anthropic Economic Index, Yale Budget Lab | Reading; record each estimate with its definition | 1 day |
| 3 | Training: cost per person, length, completion, employment after | Cost side of every training programme; now placeholders | Labor Department WIOA performance data (PIRL public-use files, state annual results); TAA annual reports; Workforce Pell rules | Browser (dol.gov refuses scripts) | 1 day |
| 4 | Effect of training on finding work | `weekly_exit_rate_trained` is a guess | WIOA Gold Standard Evaluation (Mathematica, 2022), TAA evaluation, sector-programme trials (Year Up, Per Scholas, Project QUEST) | Reading | 1 day |
| 5 | Data-center investment by firm and year, equipment share | Warner's financing | 10-K filings (EDGAR), Census construction spending, BEA fixed assets | EDGAR API (same address question); Census and BEA accept scripts | 0.5 day |
| 6 | Digital advertising revenue of firms above Kelly's thresholds | Kelly's advertising tax; the covered share (80%) is a guess | 10-K filings of the largest sellers; IAB/PwC total (cite only, report is copyrighted) | EDGAR API | 0.5 day |
| 7 | State benefit formulas: replacement rate, maximum benefit, weeks | Cost of the 75% / 26-week floor differs by state; now one national stand-in | Labor Department "Comparison of State UI Laws" and "Significant Provisions"; report ETA 218 (already downloaded, columns not yet decoded) | Browser | 1 day |
| 8 | Unemployment by state over time | Wyden's and Schatz's triggers (5.5% to 9%) | BLS LAUS | BLS API, script | 0.5 day |
| 9 | Official list of OEWS occupation groups | Confirms the rule used for 12 grouped occupations (5.6 million jobs) | BLS, OEWS technical notes | Browser | 1 hour |
| 10 | Exposure for 46 "All Other" occupations (2.0 million jobs) | Now imputed from neighbours | None exists; keep the imputation and show it | n/a | n/a |
| 11 | A second exposure measure | Shows how much results depend on one study | Felten, Raj, Seamans (AIOE); Anthropic Economic Index; Microsoft Copilot applicability scores | GitHub, if licences allow | 0.5 day |
| 12 | Profit margins of AI companies | Kelly's excess-profits tax | Filings where public; otherwise cannot be scored | EDGAR API | 0.5 day |
| 13 | Uninsured job seekers | Wyden's Jobseeker Allowance | Current Population Survey microdata | Census API, script | 1 day |

## Decisions needed from the owner

- Contact address to put in requests to SEC EDGAR (rows 1, 5, 6, 12). EDGAR requires one; no personal address is sent without a decision.
- Whether to run the range calculation now (servers, paid by the hour) or after rows 1 to 4 are filled. Running it on placeholders gives ranges of guesses.
