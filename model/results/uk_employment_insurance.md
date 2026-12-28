# UK Employment Insurance: first estimate

Written by `python3 -m aiwork.uk` from `uk_assumptions.toml`. Pounds, autumn 2026 prices, one year.

The government has not published a rate, a length or a cost. The main case here is half of previous pay for six months, the design reported in the press. The number of people starts from real Jobseeker's Allowance claims that ended in 2025 and is raised because a larger benefit attracts more claims. **The new benefit would differ from that one, so read these as orders of magnitude, not a forecast.**

## Cost at half of previous pay for six months

| AI job losses | Redundancies a year | People on the benefit | Gross, bn | Net, bn | Net, low to high, bn |
|---|---|---|---|---|---|
| today, none added | 482,000 | 148,000 | 2.4 | 1.2 | 0.2 to 1.5 |
| slow | 542,000 | 166,000 | 2.7 | 1.3 | 0.2 to 1.7 |
| best guess | 582,000 | 178,000 | 2.9 | 1.4 | 0.3 to 1.8 |
| worst case | 756,000 | 232,000 | 3.8 | 1.8 | 0.3 to 2.3 |
| stress test | 922,000 | 283,000 | 4.7 | 2.2 | 0.4 to 2.8 |

Net = after savings on Universal Credit and Jobseeker's Allowance. The low end is today's paid Jobseeker's Allowance caseload with no extra claims; the high end is the Fabian Society's caseload. AI losses are added to today's redundancies; no new jobs are credited. The first three AI rows use the peak year of scenarios by the Tony Blair Institute: about 60,000 extra redundancies in the mid-2040s, 100,000 around 2040, 274,000 in the mid-2030s. The stress test is ours: IPPR's 4.4 million jobs, spread over ten years.

## Net cost by design, bn

| Share of pay | Length | Today | Worst case |
|---|---|---|---|
| 50% | 13 weeks | 0.8 | 1.3 |
| 50% | 26 weeks | 1.2 | 1.8 |
| 65% | 13 weeks | 1.4 | 2.1 |
| 65% | 26 weeks | 2.0 | 3.1 |
| 80% | 13 weeks | 2.0 | 3.1 |
| 80% | 26 weeks | 2.9 | 4.5 |

No cap beyond the one inside the average award, so the higher rows may be too high. More claims and longer claims are included.

## Training places a year for people displaced by AI

| AI job losses | Extra people a year | Places if 21% train | Places if 34% train | Course cost, bn |
|---|---|---|---|---|
| slow | 60,000 | 13,000 | 20,000 | 0.02 to 0.07 |
| best guess | 100,000 | 21,000 | 34,000 | 0.04 to 0.12 |
| worst case | 274,000 | 58,000 | 93,000 | 0.11 to 0.33 |
| stress test | 440,000 | 92,000 | 150,000 | 0.18 to 0.54 |

The shares are from Scottish surveys of people made redundant: 21% to 34% trained afterwards. For scale: all Skills Bootcamps in England had 60,410 starts in 2023-24.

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
| This model, today | 50%, 6 months | 148,000 | 1.2 |
| Resolution Foundation, 2023 | 65%, 6 months, capped at median pay | 93,000 | 0.9 |
| Fabian Society, 2023 | 50%, 6 months, people on Universal Credit also gain | 330,000 | 1.8 |
| Think Labour, 2026 | 80%, 6 months, includes ill health, everyone claims | not given | 4.0 |
| Press reports, December 2026 | about half of pay, 6 months | not given | over 1 |

The caseload is a fair check on the Fabian Society's other option, 170,000 people when Universal Credit claimants get no extra reward: ours starts from claims records and a US study, theirs from a household survey. The net costs are not independent, because the Universal Credit savings come from the Fabian and Think Labour papers. The Fabian figure in the table is higher mainly because many Universal Credit claimants would also claim; if the government chooses that route, use it, not ours.

## Main gaps

- How many more people would claim a larger benefit. This moves the cost most. The only direct measurement is American and covers much smaller changes.
- The AI scenarios describe peak years well ahead. In June 2026 about half of firms told the ONS that AI had not changed their headcount, and under 7% in any size group reported a cut. Costs in the next few years would be nearer the first row.
- The claims data include people who left work for other reasons, and people who get National Insurance credits only. They cannot be separated in the published tables.
- Claims are assumed to grow in step with redundancies.
- Pay of the people affected. Office jobs exposed to AI may pay more or less than the average used here.
- Effect of training on work and pay is not included, so this shows costs, not value for money.
- Self-employed people and those who leave work through ill health are not covered.
