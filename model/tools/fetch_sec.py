"""Revenue, operating income and capital spending of AI, cloud and advertising companies from SEC EDGAR.

Usage: SEC_USER_AGENT="Your Company you@example.com" python3 tools/fetch_sec.py
SEC asks automated clients to name themselves and give a contact address; keep yours outside the repository.
Writes data/sec/companies.csv, trailing twelve months: last full year + this year to date - same period last year.
"""
import csv
import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "sec" / "companies.csv"
CIK = {"MSFT": 789019, "GOOGL": 1652044, "AMZN": 1018724, "META": 1326801, "ORCL": 1341439, "NVDA": 1045810, "CRWV": 1769628,
       "AAPL": 320193, "AVGO": 1730168, "PLTR": 1321655, "APP": 1751008, "SNAP": 1564408, "PINS": 1506293, "RDDT": 1713445, "TTD": 1671933}
TAGS = {"revenue": ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "RevenueFromContractWithCustomerIncludingAssessedTax"],
        "operating_income": ["OperatingIncomeLoss"],
        "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"]}


def days(x):
    return (date.fromisoformat(x["end"]) - date.fromisoformat(x["start"])).days


def ttm(facts, tags):
    """(value, period end) for the tag with the most recent data."""
    best = None
    for tag in tags:
        rows = [x for x in facts.get(tag, {}).get("units", {}).get("USD", []) if "start" in x and x.get("form") in ("10-K", "10-Q")]
        years = {x["end"]: x for x in rows if 350 <= days(x) <= 380}
        if not years:
            continue
        year = years[max(years)]
        value, end = year["val"], year["end"]
        ytd = [x for x in rows if x["end"] > end and abs((date.fromisoformat(x["start"]) - date.fromisoformat(end)).days) <= 7]
        if ytd:
            now = max(ytd, key=lambda x: x["end"])
            prior = [x for x in rows if abs(days(x) - days(now)) <= 8 and abs((date.fromisoformat(now["end"]) - date.fromisoformat(x["end"])).days - 365) <= 8]
            if not prior:
                raise ValueError("no matching period last year")
            value, end = value + now["val"] - prior[-1]["val"], now["end"]
        if best is None or end > best[1]:
            best = (value, end)
    return best


def one(item):
    ticker, cik = item
    url = "https://data.sec.gov/api/xbrl/companyfacts/CIK%010d.json" % cik
    raw = subprocess.run(["curl", "-sSf", "--compressed", "-m", "50", "-A", os.environ["SEC_USER_AGENT"], url], capture_output=True, text=True, check=True).stdout
    j = json.loads(raw)
    row = {"ticker": ticker, "name": j["entityName"]}
    for k, tags in TAGS.items():
        v = ttm(j["facts"]["us-gaap"], tags)
        row[k], row[k + "_period_end"] = v if v else ("", "")
    return row


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:          # SEC allows 10 requests a second
        rows = list(pool.map(one, CIK.items()))
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r["ticker"], r["revenue_period_end"], "rev %.1f op %.1f (%.0f%%) capex %.1f" % (
            r["revenue"] / 1e9, r["operating_income"] / 1e9, 100 * r["operating_income"] / r["revenue"], (r["capex"] or 0) / 1e9), r["capex_period_end"])
