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
| [Sector programmes, four randomised evaluations](https://www.nber.org/papers/w28248) (Katz, Roth, Hendra, Schaberg) | Earnings up 14% to 39% about a year after training, through better-paid jobs more than through more employment. Participants are mostly low-wage workers without degrees who passed a screening. One of four WorkAdvance providers had little effect. Cost per person: WorkAdvance $4,459 to $7,527 net, Project Quest about $10,500, Year Up about $28,000 | Working paper read in its main sections (2020 version; the 2022 journal version was not read); [J-PAL review](https://www.povertyactionlab.org/sites/default/files/publication/Evidence-Review_Sectoral-Employment_2222022_0.pdf) in part |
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

## 5. AI companies: receipts, investment, advertising, profits

US receipts from AI services, annual rate in late 2026:

| Seller | US figure used | Basis |
|---|---|---|
| Anthropic | $57 billion | [Prospectus of 19 November 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm): run rate about $81 billion on 31 October 2026; 70.6% of January-September revenue from US customers ($23.5 of $33.2 billion). Reported revenue for July-September: $17.0 billion |
| OpenAI | $30 billion | [Press](https://finance.yahoo.com/technology/ai/articles/openai-projects-70-billion-annualized-113114847.html): annual rate near $50 billion in autumn 2026; no public filing. The 60% US share is a guess |
| Everyone else (Google, Microsoft, xAI and others) | $20 billion | A guess: none of them reports sales of AI models separately |

Run rate is a company metric, not audited revenue. Some sales may be counted twice where one company resells another's model; the Schatz bill deducts resale. Disclosure: the assistant that helped build this model, Claude, is made by Anthropic.

Investment: Microsoft, Alphabet, Amazon, Meta, Oracle and CoreWeave spent $737 billion in the last twelve months (`data/sec/`); the AI segment of [SpaceX](https://www.sec.gov/Archives/edgar/data/1181412/000162828026042639/spaceexplorationtechnologi.htm) spent $7.7 billion in January-March 2026, or $31 billion a year. Of the $768 billion, 80% is taken as US (Alphabet has 77% of its long-lived assets in the US, Meta 88% at the end of 2025) and 85% as data centers (a guess, mainly for Amazon's warehouses): about $520 billion. Four profitable companies hold 80% of the total. Equipment share of 60%: servers against buildings are 64 to 36 at Meta and 53 to 47 at Amazon.

US digital advertising in 2025: Google about $141 billion (48% of $294.7 billion), Meta about $79 billion (40% of $196.2 billion, Canada included), Amazon about $47 billion (68% of $68.6 billion). Together about $267 billion, 91% of the IAB/PwC total of $294.6 billion. Each US share is the company's share of revenue in the US, not of advertising alone (for Meta, January-September 2026).

Profits above 40% of receipts, last twelve months: Nvidia $94 billion, Microsoft $25 billion, Broadcom $12 billion, AppLovin $3 billion, Palantir under $1 billion. Alphabet, Meta, Amazon, Oracle and Apple are below 40%. Operating income stands in for taxable income, which is not public and is usually lower.
