# Published evidence behind the assumptions

Collected 2026-12-28. "Read" says what was actually read: the source itself, or only coverage of it.

## 1. How many jobs could be displaced

| Source | Estimate | Horizon | Read |
|---|---|---|---|
| [Goldman Sachs Research, August 2025](https://www.goldmansachs.com/insights/articles/how-will-ai-affect-the-global-workforce) | 6-7% of US workers; 3% to 14% under other assumptions; 2.5% of employment at risk if today's uses spread across the economy; unemployment about half a point above trend during the transition | about 10 years | Goldman's own article |
| Goldman Sachs Research, 22 October 2026 | about 9% of US workers, roughly 15 million | a decade | [Press coverage](https://finance.yahoo.com/economy/policy/articles/happens-ai-takes-15-million-163553685.html) only |
| [Tufts Digital Planet, American AI Jobs Risk Index](https://digitalplanet.tufts.edu/ai-and-the-emerging-geography-of-american-job-risk-page/) | 9.3 million jobs at risk; 2.7 to 19.5 million | 2-5 years | Search summary only |
| CBO, 2026 outlooks | No displacement figure found; AI enters as higher productivity | n/a | Search summary only |

Used: 3% low, 9% middle, 14% high. "Displaced" means having to change jobs, not staying unemployed.

Check: with 9% displaced the model's unemployment rate peaks about 0.9 point above the baseline; Goldman's August 2025 article gives about half a point for its 6-7%. The model is somewhat more pessimistic per displaced worker.

These are all forecasts by assumption. No source here observes job loss of this size.

## 2. Does training help displaced workers find work

| Source | Finding | Read |
|---|---|---|
| [WIA Adult and Dislocated Worker experiment, 30-month report](https://www.dol.gov/sites/dolgov/files/ETA/publications/ETAOP_2018-04_1-WIA-30mo-main-rpt.pdf) (Mathematica for the Labor Department, 2017) | Evidence on training inconclusive, but "does not have positive impacts in the 30 months after study enrollment". One-to-one help from staff did work: earnings up 7% to 20%. Only about two in five trainees who trained for an occupation found a job in it | Summary and training chapters |
| [Trade Adjustment Assistance, FY 2023 report](https://www.dol.gov/sites/dolgov/files/ETA/tradeact/pdfs/AnnualReport23.pdf), table 23 | Employed two quarters after exit: 77.0% without training, 77.2% with training and a credential, 71.8% with training but no credential. Not an experiment: the groups may differ | Tables |
| [Sector programmes, four randomised evaluations](https://www.nber.org/papers/w28248) (Katz, Roth, Hendra, Schaberg) | Earnings up 12% to 34%, through better-paid jobs more than through more employment. Programmes screen applicants and work with employers | Abstract; [J-PAL review](https://www.povertyactionlab.org/sites/default/files/publication/Evidence-Review_Sectoral-Employment_2222022_0.pdf) in part |
| [Hyman, Trade Adjustment Assistance](https://www.census.gov/library/working-papers/2022/adrm/CES-WP-22-05.html) | About $50,000 more in cumulative earnings over ten years; the yearly gain fades to nothing by then | Abstract |

Used: training does not speed up finding work; its possible gain is higher pay, 0% to 34%.

What this means for a training plan: general publicly funded courses have weak evidence behind them. The programmes that worked chose the occupation with employers, screened applicants and helped with placement.

## 3. Cost, length, completion

| Item | Value | Source |
|---|---|---|
| Training funds per person trained, Dislocated Worker | $4,760 ($176.7 million, 37,119 people) | WIOA PY 2024, `data/wioa/` |
| Same, Adult programme | $2,469 | WIOA PY 2024 |
| Average training cost, Trade Adjustment Assistance | $15,972 for courses averaging 507 days, about $31.50 a day | TAA FY 2023, tables 14 and 16 |
| Year Up, net cost per participant | $23,135 | J-PAL review |
| Completed training | 76.9% (TAA); 79% finished at least one programme (WIA) | TAA table 14; WIA report |
| Credential rate, Dislocated Worker | 75.1% | WIOA PY 2024 |
| Employed two quarters after exit, Dislocated Worker | 69.0% | WIOA PY 2024 |
| Start of training | near the end of the third month after entering the study | WIA report |
| Workforce Pell courses | at least 8 and fewer than 15 weeks, 150 to under 600 clock hours; completion and placement at least 70% | [Final rule, 19 May 2026](https://www.govinfo.gov/content/pkg/FR-2026-05-19/pdf/2026-10013.pdf) |

The WIOA figure is what the programme paid, not the full price: Pell grants and the trainee's own money come on top.

## 4. A second measure of AI exposure

Microsoft's AI applicability score comes from real Copilot conversations; the Eloundou score used in the model comes from ratings of tasks. For the 771 occupations with both:

- Rank correlation 0.72.
- Of the 191 retraining targets (Eloundou 0.50 or more), 118 are also in Microsoft's top 191. They hold 26.2 of the 41.2 million jobs.
- Paralegals, the group proposed for the pilot course, are a target on the first measure (0.53) but rank about 655th of 771 on the second (0.06). The choice of pilot occupation needs evidence beyond one score.
