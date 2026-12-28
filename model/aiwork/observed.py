"""Observed unemployment-insurance figures from Labor Department report ETA 5159 and BLS series.

Columns (Labor Department data map, table ar5159): c21 + c22 continued weeks claimed (state programme),
c38 weeks compensated, c39 weeks compensated for total unemployment, c46 amount paid for those weeks,
c51 first payments, c56 final payments (people who used up their benefits).
"""
import csv

from .data import ROOT


def _bls(series_id, start, end, path=ROOT / "data" / "bls" / "series.csv"):
    with open(path, newline="") as f:
        return [float(r["value"]) for r in csv.DictReader(f)
                if r["series_id"] == series_id and start <= r["year"] + "-" + r["month"] <= end]


def ui_observed(start="2025-12", end="2026-11", path=ROOT / "data" / "dol" / "ar5159_2015_on.csv"):
    """Twelve-month national figures (50 states, DC, Puerto Rico, Virgin Islands)."""
    t = dict.fromkeys(("c21", "c22", "c38", "c39", "c46", "c51", "c56"), 0.0)
    months = set()
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            if start <= r["rptdate"][:7] <= end:
                months.add(r["rptdate"][:7])
                for k in t:
                    t[k] += float(r[k] or 0)
    unemployed = _bls("LNS13000000", start, end)
    earnings = _bls("CES0500000011", start, end)
    unemployed_mean = 1000 * sum(unemployed) / len(unemployed)
    weeks = 52 * len(months) / 12
    benefit = t["c46"] / t["c39"]
    return {
        "months": len(months),
        "average_weekly_benefit": benefit,
        "benefit_share_of_average_earnings": benefit / (sum(earnings) / len(earnings)),
        "average_weeks_paid": t["c38"] / t["c51"],
        "exhaustion_rate": t["c56"] / t["c51"],
        "first_payments": t["c51"],
        "recipiency_claimed": (t["c21"] + t["c22"]) / weeks / unemployed_mean,
        "recipiency_paid": t["c38"] / weeks / unemployed_mean,
    }


if __name__ == "__main__":
    for k, v in ui_observed().items():
        print("%-36s %.4g" % (k, v))
