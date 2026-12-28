# UK Employment Insurance: first estimate

Written by `python3 -m aiwork.uk` from `uk_assumptions.toml`. Pounds, autumn 2026 prices, one year.

The government has not published a rate, a length or a cost. The main case here is half of previous pay for six months, the design reported in the press. **Several inputs are our judgement, so read these as orders of magnitude, not a forecast.**

## Cost at half of previous pay for six months

| AI job losses | Redundancies a year | People on the benefit | Gross, bn | Net, bn | Net, low to high, bn |
|---|---|---|---|---|---|
| today, none added | 482,000 | 92,000 | 1.5 | 0.8 | 0.3 to 1.3 |
| slow | 542,000 | 103,000 | 1.7 | 0.9 | 0.4 to 1.5 |
| best guess | 582,000 | 111,000 | 1.8 | 0.9 | 0.4 to 1.6 |
| worst case | 756,000 | 144,000 | 2.4 | 1.2 | 0.5 to 2.1 |
| stress test | 901,000 | 172,000 | 2.9 | 1.4 | 0.6 to 2.5 |

Net = after savings on Universal Credit and Jobseeker's Allowance. The range moves claiming, job finding and savings together, so it is wide on purpose. AI losses are added to today's redundancies; no new jobs are credited. The first three AI rows use the peak year of scenarios by the Tony Blair Institute: about 60,000 extra redundancies in the mid-2040s, 100,000 around 2040, 274,000 in the mid-2030s. The stress test is ours: 14% of jobs in ten years, the top of a US range.

## Net cost by design, bn

| Share of pay | Length | Today | Worst case |
|---|---|---|---|
| 50% | 13 weeks | 0.5 | 0.8 |
| 50% | 26 weeks | 0.8 | 1.2 |
| 65% | 13 weeks | 0.6 | 1.0 |
| 65% | 26 weeks | 1.0 | 1.6 |
| 80% | 13 weeks | 0.8 | 1.2 |
| 80% | 26 weeks | 1.2 | 1.9 |

No cap beyond the one inside the average award, and no change in behaviour: a more generous benefit would probably lengthen claims, so the higher rows are more likely too low.

## Training places a year for people displaced by AI

| AI job losses | Extra people a year | Places if 20% train | Places if 50% train | Course cost, bn |
|---|---|---|---|---|
| slow | 60,000 | 12,000 | 30,000 | 0.02 to 0.11 |
| best guess | 100,000 | 20,000 | 50,000 | 0.04 to 0.18 |
| worst case | 274,000 | 55,000 | 137,000 | 0.11 to 0.49 |
| stress test | 419,000 | 84,000 | 210,000 | 0.16 to 0.75 |

For scale: all Skills Bootcamps in England had 60,410 starts in 2023-24.

## Does the income last until the course ends?

Weeks of a 16-week course left without insurance income.

| Course starts | 13 weeks of insurance | 26 weeks of insurance |
|---|---|---|
| 4 weeks before the job ends | 0 | 0 |
| when the job ends | 3 | 0 |
| 8 weeks after | 11 | 0 |
| 13 weeks after | 16 | 3 |

In US experiments trainees typically enrolled near the end of the third month. At that pace even six months of insurance ends before a 16-week course does. Statutory notice in the UK is 1 to 12 weeks, so starting during notice is possible for many people.

## Comparison with published estimates

| Source | Design | People | Net cost, bn |
|---|---|---|---|
| This model, today | 50%, 6 months, redundancies only | 92,000 | 0.8 |
| Resolution Foundation, 2023 | 65%, 6 months, capped at median pay | 93,000 | 0.9 |
| Fabian Society, 2023 | 50%, 6 months, people on Universal Credit also gain | 330,000 | 1.8 |
| Think Labour, 2026 | 80%, 6 months, includes ill health, everyone claims | not given | 4.0 |
| Press reports, December 2026 | about half of pay, 6 months | not given | over 1 |

The caseload matches the Resolution Foundation's, but that is a weak test: we chose the claiming and job-finding inputs, and the savings share partly comes from the same report. The Fabian estimate is higher mainly because many Universal Credit claimants would also claim; if the government chooses that route, use it, not ours.

## Main gaps

- How many people made redundant would qualify and claim. This drives the cost most, and it is our guess.
- The AI scenarios are one institute's, and they describe peak years well ahead. Costs in the next few years would be nearer the first row.
- Pay of the people affected. Office jobs exposed to AI may pay more or less than the average used here.
- Effect of training on work and pay is not included, so this shows costs, not value for money.
- Self-employed people and those who leave work through ill health are not covered.
