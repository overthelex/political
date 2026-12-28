"""Fetch labour-market series from the BLS public data API (v1, no key) into data/bls/series.csv.

Usage: python3 tools/fetch_bls.py     (uses curl; the API allows 25 series and 10 years per request)
"""
import csv
import json
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "bls"
SERIES = {
    "LNS14000000": "Unemployment rate, %, seasonally adjusted (U-3)",
    "LNS13327707": "U-4 rate, %: unemployed plus discouraged workers",
    "LNS11000000": "Civilian labor force, thousands",
    "LNS13000000": "Unemployed, thousands",
    "LNS13008275": "Mean duration of unemployment, weeks",
    "LNS13008276": "Median duration of unemployment, weeks",
    "LNS13008396": "Unemployed less than 5 weeks, thousands",
    "LNS13008636": "Unemployed 27 weeks and over, thousands",
    "CES0500000011": "Average weekly earnings, all private employees, dollars",
    "JTS000000000000000LDL": "Layoffs and discharges, thousands (JOLTS)",
}


def main(start="2017", end="2026"):
    body = json.dumps({"seriesid": list(SERIES), "startyear": start, "endyear": end})
    raw = subprocess.run(["curl", "-sS", "-m", "90", "-H", "Content-Type: application/json", "-d", body,
                          "https://api.bls.gov/publicAPI/v1/timeseries/data/"], capture_output=True, text=True, check=True).stdout
    r = json.loads(raw)
    if r["status"] != "REQUEST_SUCCEEDED":
        raise SystemExit(r["message"])
    rows = []
    for s in r["Results"]["series"]:
        for d in s["data"]:
            if d["period"].startswith("M") and d["period"] != "M13" and d["value"] not in ("-", ""):
                rows.append((s["seriesID"], d["year"], d["period"][1:], d["value"]))
    rows.sort()
    OUT.mkdir(exist_ok=True)
    with open(OUT / "series.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["series_id", "year", "month", "value"])
        w.writerows(rows)
    (OUT / "series_names.json").write_text(json.dumps(SERIES, indent=1) + "\n")
    return rows, r["message"]


if __name__ == "__main__":
    rows, msg = main()
    print(len(rows), "rows;", msg[:3])
    for sid in SERIES:
        x = [(y, m, float(v)) for s, y, m, v in rows if s == sid]
        print(sid, len(x), x[0][:2] if x else "EMPTY", x[-1] if x else "", "mean of last 12: %.2f" % (sum(v for *_, v in x[-12:]) / 12) if len(x) >= 12 else "")
