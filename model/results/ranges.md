# Ranges: six bills under uncertain assumptions

197,600 draws. In each, 20 unknown assumptions are picked at random from the ranges in `ranges.toml`.

**How to read this.** The ranges show what follows from the assumptions, not the odds of what will happen. 17 of the 20 ranges are our judgement, not measurements. Bills are scored only in part. Assumptions are drawn independently, though fast AI growth and high displacement would probably come together.

Billions of dollars over 10 years, not discounted. Range = 5th to 95th percentile. The number after a driver is its rank correlation with the outcome.

## Background

- Displaced: 14 million people, range 7 to 19.
- Peak unemployment rate: 5.0%, range 4.6% to 5.7% (4.2% today).
- Courses for every displaced worker who wants one: $27 billion, range 8 to 71. Tuition only, without income support.

## Revenue

| Bill | Middle | Range | What drives it |
|---|---|---|---|
| Casar (D), H.R. 10044 | 89 | 36 to 226 | growth of AI receipts (+0.96), AI receipts today (+0.24) |
| Kelly (D), S. 5518 | 583 | 330 to 837 | taxable profit against reported profit (+0.95), growth of advertising (+0.28) |
| Sanders (I), S. 4825 | 2251 | 1124 to 3375 | value of the fund (+1.00) |
| Schatz (D), S. 5664 | 214 | 82 to 555 | growth of AI receipts (+0.97), AI receipts today (+0.24) |
| Warner (D), S. 5055 | 117 | 63 to 210 | growth of data-center investment (+0.88), share held by profitable firms (+0.29) |

Sanders: the range runs from $2 trillion to the sponsor's own $7 trillion for the value of the fund.

## Spending

| Bill | Middle | Range | What drives it |
|---|---|---|---|
| Kelly (D), S. 5518 | 29 | 15 to 48 | share of jobs displaced (+0.76), share receiving benefits after reform (+0.56) |
| Schatz (D), S. 5664 | 122 | 44 to 247 | share of displaced who train (+0.79), share of jobs displaced (+0.48) |
| Wyden (D), draft GOE26485 | 67 | 31 to 124 | share receiving benefits after reform (+0.68), share of jobs displaced (+0.63) |

## Does the revenue cover the scored spending

| Bill | Middle balance | Range | Covered in |
|---|---|---|---|
| Kelly (D), S. 5518 | 554 | 299 to 808 | 100% of draws |
| Schatz (D), S. 5664 | 91 | -103 to 439 | 76% of draws |

Schatz spending is the training income programme alone; the bill also pays for relocation, wage subsidies and health coverage, which are not scored, so the true share of covered draws is lower.

Rerun on a server: `python3 -m aiwork.montecarlo --draws 197600 --workers 190`, then `python3 -m aiwork.ranges_report`.
