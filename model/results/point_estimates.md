# Point estimates: six bills, three scenarios

**Illustrative only.** Every behavioural number in `assumptions.toml` is a placeholder or unverified, and each bill is scored only in part (see "Not scored"). Do not cite these figures. They show that the model runs end to end and what it will compare.

Totals over 10 years, in billions of dollars, not discounted, not adjusted for inflation.

## Inputs

- Employment: 830 occupations, 155.5 million jobs (OEWS, May 2025).
- Exposure scores: 771 occupations matched directly; 12 are groups of detailed codes and take the mean of their parts; 46 "All Other" occupations (2.0 million jobs) have no score and take the mean of their broad group, which is an imputation; 1 have none and count as zero.
- Mean annual wage: $69,735 for all jobs, $81,058 for displaced jobs (weighted by exposure).
- Retraining targets (exposure of 0.50 or more): 198 occupations, 41.7 million jobs.

## Scenarios

| Scenario | Intensity | Displaced over 10 years | Peak year | Peak unemployment rate |
|---|---|---|---|---|
| low | 5% | 2.7 million | 0.5 million | 4.4% |
| mid | 15% | 8.0 million | 1.7 million | 4.7% |
| high | 40% | 21.2 million | 5.9 million | 5.9% |

## Scenario: low

| Bill | Revenue scored | Spending scored | Revenue minus spending | Training places the rest pays for |
|---|---|---|---|---|
| Casar (D) (H.R. 10044) | 251 | none scored | 251 | n/a |
| Kelly (D) (S. 5518) | 207 | 6 | 201 | 25.1 million |
| Sanders (I) (S. 4825) | 3500 | none scored | 3500 | n/a |
| Schatz (D) (S. 5664) | 657 | 18 | 640 | n/a |
| Warner (D) (S. 5055) | 122 | none scored | 122 | 15.2 million |
| Wyden (D) (draft GOE26485) | none scored | 15 | n/a | n/a |

## Scenario: mid

| Bill | Revenue scored | Spending scored | Revenue minus spending | Training places the rest pays for |
|---|---|---|---|---|
| Casar (D) (H.R. 10044) | 251 | none scored | 251 | n/a |
| Kelly (D) (S. 5518) | 207 | 18 | 189 | 23.6 million |
| Sanders (I) (S. 4825) | 3500 | none scored | 3500 | n/a |
| Schatz (D) (S. 5664) | 657 | 53 | 604 | n/a |
| Warner (D) (S. 5055) | 122 | none scored | 122 | 15.2 million |
| Wyden (D) (draft GOE26485) | none scored | 45 | n/a | n/a |

## Scenario: high

| Bill | Revenue scored | Spending scored | Revenue minus spending | Training places the rest pays for |
|---|---|---|---|---|
| Casar (D) (H.R. 10044) | 285 | none scored | 285 | n/a |
| Kelly (D) (S. 5518) | 207 | 47 | 159 | 19.9 million |
| Sanders (I) (S. 4825) | 3500 | none scored | 3500 | n/a |
| Schatz (D) (S. 5664) | 657 | 141 | 517 | n/a |
| Warner (D) (S. 5055) | 122 | none scored | 122 | 15.2 million |
| Wyden (D) (draft GOE26485) | none scored | 120 | n/a | n/a |

## Detail and limits by bill (middle scenario)

### Casar (D), with Foushee, Jacobs: AI Tax and Work Protection Act

H.R. 10044, 2026-08-06. Text: `greg-casar/official/2026-08-06-hr10044-ai-tax-and-work-protection-act-bill-text.md`. Read: summary by the collection agent from the bill text.

- Revenue, token tax: $251 billion.

### Kelly (D): Make AI Work for Americans Act (AI Horizon Fund)

S. 5518, 2026-09-24. Text: `mark-kelly/official/2026-09-24-make-ai-work-for-americans-act-section-by-section.md`. Read: section-by-section read in full; usage-tax unit checked in the bill text.

- Revenue, ad tax: $207 billion.
- Spending, ui topup (paid by fund): $18 billion.
- Note: usage tax not scored: on text it is about 0.0044% of sales at $10 per million tokens; needs data volumes for images and video.
- Not scored: Excess profits tax: 50% of profits above 40% of gross receipts, AI companies over $100 million (sec. 203).
- Not scored: At least $225 million a year for unemployment-system modernisation (sec. 505).

### Sanders (I): American A.I. Sovereign Wealth Fund Act

S. 4825, 2026-06-18. Text: `bernie-sanders/official/2026-06-18-s4825-american-ai-sovereign-wealth-fund-act-bill-text.md`. Read: summary by the collection agent from the bill text; fund value from his floor remarks of 2026-06-22.

- Revenue, equity fund: $3500 billion.
- Note: fund value is the sponsor's estimate and is held flat; no market reaction modelled.

### Schatz (D), with Booker: FUTURE of Workers Act

S. 5664, 2026-09-30. Text: `brian-schatz/official/2026-09-30-s5664-future-of-workers-act-bill-text.md`. Read: numeric provisions read in the bill text; eligibility rules not read.

- Revenue, tiered receipts tax: $657 billion.
- Spending, income payments (paid by federal): $53 billion.
- Not scored: Employer contribution tied to a displacement ratio, up to 2%, and a tax on taxable income of covered employers (2/4/6%).
- Not scored: Relocation aid up to $10,000, wage subsidies after placement (75/75/75/50/25% of the wage gap), health coverage, 25% upskilling credit.

### Warner (D): National Workforce Transition Fund Act

S. 5055, 2026-07-21. Text: `mark-warner/official/2026-07-21-s5055-national-workforce-transition-fund-act-bill-text.md`. Read: summary by the collection agent from the bill text; mechanism not re-read.

- Revenue, bonus depreciation: $122 billion.

### Wyden (D), with Schumer, Bennet, Warren: Stability and Opportunity for Workers Act

draft GOE26485, released 2026-10-23. Text: `ron-wyden/official/2026-10-23-stability-and-opportunity-for-workers-act-section-by-section.md`. Read: section-by-section read in full; bill text not read line by line.

- Spending, ui reform (paid by states): $45 billion.
- Spending, transition wages (paid by federal): $0 billion.
- Note: transition wages: 0 extra weeks needed for a 12-week course starting in week 8.
- Not scored: Extended Benefits made fully federal, with triggers from 5.5% unemployment (title II).
- Not scored: Jobseeker Allowance, $250 a week for 26 weeks, for people outside unemployment insurance (title IV).
- Not scored: Transition Scholarship pilot, $25 per dependent, short-time compensation, EITC change.
- Not scored: Data-center gross-receipts tax (separate discussion draft).
