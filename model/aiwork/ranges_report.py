"""results/ranges.json -> results/ranges.md. Formatting only, no simulation."""
import json

from . import bills, data
from .montecarlo import load_ranges

NAMES = {"displaced_share": "share of jobs displaced", "receipts_growth": "growth of AI receipts", "us_ai_service_receipts": "AI receipts today",
         "excess_profits_factor": "taxable profit against reported profit", "ad_revenue_growth": "growth of advertising",
         "sovereign_fund_value": "value of the fund", "capex_growth": "growth of data-center investment", "taxable_share": "share held by profitable firms",
         "take_up": "share of displaced who train", "cost_per_trainee": "cost per trainee", "recipiency_rate": "share receiving benefits after reform",
         "weekly_exit_rate": "speed of finding work", "enroll_week": "week training starts", "steepness": "how sudden displacement is",
         "ad_covered_share": "share of advertising covered", "ai_datacenter_capex": "data-center investment today"}


def write():
    r = json.loads((data.ROOT / "results" / "ranges.json").read_text())
    o, b, ranges = r["outcomes"], bills.load_bills(), load_ranges()
    f = lambda x: "%.0f" % x
    row = lambda name, d: "| %s | %s | %s to %s | %s |" % (name, f(d["p50"]), f(d["p5"]), f(d["p95"]),
                                                          ", ".join("%s (%+.2f)" % (NAMES.get(p.split(".")[-1], p), c) for p, c in d["drivers"][:2] if abs(c) >= 0.1))
    label = lambda k: "%s, %s" % (b[k]["sponsor"].split(",")[0], b[k]["number"].split(",")[0])
    guess = sum(p["basis"] == "judgement" for p in ranges)
    n = o["displaced_million"]
    L = ["# Ranges: six bills under uncertain assumptions", "",
         "%s draws. In each, %d unknown assumptions are picked at random from the ranges in `ranges.toml`." % (format(r["draws"], ","), len(ranges)), "",
         "**How to read this.** The ranges show what follows from the assumptions, not the odds of what will happen. %d of the %d ranges are our judgement, not measurements. Bills are scored only in part. Assumptions are drawn independently, though fast AI growth and high displacement would probably come together." % (guess, len(ranges)), "",
         "Billions of dollars over 10 years, not discounted. Range = 5th to 95th percentile. The number after a driver is its rank correlation with the outcome.", "",
         "## Background", "",
         "- Displaced: %.0f million people, range %.0f to %.0f." % (n["p50"], n["p5"], n["p95"]),
         "- Peak unemployment rate: %.1f%%, range %.1f%% to %.1f%% (%.1f%% today)." % (*(o["peak_unemployment_pct"][q] for q in ("p50", "p5", "p95")), 100 * data.load_assumptions()["labor_market"]["baseline_unemployment_rate"]),
         "- Courses for every displaced worker who wants one: $%s billion, range %s to %s. Tuition only, without income support." % tuple(f(o["training_all_takers"][q]) for q in ("p50", "p5", "p95")), "",
         "## Revenue", "", "| Bill | Middle | Range | What drives it |", "|---|---|---|---|"]
    L += [row(label(k), o[k + ".revenue_total"]) for k in b if k + ".revenue_total" in o]
    L += ["", "Sanders: the range runs from $2 trillion to the sponsor's own $7 trillion for the value of the fund.", "",
          "## Spending", "", "| Bill | Middle | Range | What drives it |", "|---|---|---|---|"]
    L += [row(label(k), o[k + ".spending_total"]) for k in b if k + ".spending_total" in o]
    L += ["", "## Does the revenue cover the scored spending", "", "| Bill | Middle balance | Range | Covered in |", "|---|---|---|---|"]
    L += ["| %s | %s | %s to %s | %.0f%% of draws |" % (label(k), *(f(o[k + ".net"][q]) for q in ("p50", "p5", "p95")), 100 * o[k + ".net"]["share_positive"]) for k in b if k + ".net" in o]
    L += ["", "Schatz spending is the training income programme alone; the bill also pays for relocation, wage subsidies and health coverage, which are not scored, so the true share of covered draws is lower.", "",
          "Rerun on a server: `python3 -m aiwork.montecarlo --draws 197600 --workers 190`, then `python3 -m aiwork.ranges_report`."]
    p = data.ROOT / "results" / "ranges.md"
    p.write_text("\n".join(L) + "\n")
    return p


if __name__ == "__main__":
    print(write())
