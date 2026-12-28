"""Ranges: score every bill many times, drawing the unknown assumptions from ranges.toml.

A simulation: run it on a server, not on a laptop.  python3 -m aiwork.montecarlo --draws 201600 --workers 126
Each draw has its own seed, so results do not depend on the number of workers.
"""
import argparse
import copy
import json
import math
import random
import tomllib
from multiprocessing import Pool

from . import bills, data, scenarios


def load_ranges(path=data.ROOT / "ranges.toml"):
    with open(path, "rb") as f:
        return tomllib.load(f)["parameter"]


def draw(ranges, seed):
    rng, out = random.Random(seed), {}
    for p in ranges:
        v = p["values"]
        if p["kind"] == "triangular":
            out[p["key"]] = rng.triangular(v[0], v[2], v[1])
        elif p["kind"] == "uniform":
            out[p["key"]] = rng.uniform(v[0], v[1])
        elif p["kind"] == "uniform_int":
            out[p["key"]] = rng.randint(v[0], v[1])
        else:
            raise ValueError(p["kind"])
    return out


def setup():
    """Everything that does not change between draws."""
    a = data.load_assumptions()
    occ = data.load_oews(data.find_oews())
    exposure = data.load_exposure(measure=a["exposure"]["measure"])
    direct, rest = data.join(occ, exposure)
    pairs = direct + [(o, e) for o, e, _ in data.fill_missing(rest, exposure, occ)[0]]
    paid = [(o, e) for o, e in pairs if o.annual_mean_wage]
    waged = [o for o in occ if o.annual_mean_wage]
    return {"a": a, "bills": bills.load_bills(), "jobs": sum(o.employment for o in occ),
            "wage": sum(o.employment * e * o.annual_mean_wage for o, e in paid) / sum(o.employment * e for o, e in paid),
            "average_wage": sum(o.employment * o.annual_mean_wage for o in waged) / sum(o.employment for o in waged)}


def one(ctx, x):
    """Outcomes of one draw, billions of dollars over the horizon."""
    a = copy.deepcopy(ctx["a"])
    for k, v in x.items():
        if "." in k:
            block, name = k.split(".")
            if name not in a[block]:
                raise KeyError(k)
            a[block][name] = v
    s = scenarios.Scenario("draw", 0.0, a["scenarios"]["mid"]["horizon_years"], x["midpoint_year"], x["steepness"])
    lost = ctx["jobs"] * x["displaced_share"]
    displaced = [lost * (scenarios.adoption(s, y) - scenarios.adoption(s, y - 1)) for y in range(1, s.horizon_years + 1)]
    out = {"displaced_million": lost / 1e6, "peak_unemployment_pct": 100 * max(bills.unemployment_path(displaced, a)),
           "training_all_takers": lost * a["training"]["take_up"] * a["training"]["cost_per_trainee"] / 1e9}
    for name, bill in ctx["bills"].items():
        r = bills.score(bill, displaced, ctx["wage"], ctx["average_wage"], a)
        rev = dict(r["revenue"])
        if "excess_profits" in rev:
            rev["excess_profits"] *= x["excess_profits_factor"]
        if "equity_fund" in rev:
            rev["equity_fund"] *= x["sovereign_fund_value"] / bill["revenue"][0]["sponsor_value"]
        for k, v in rev.items():
            out["%s.revenue.%s" % (name, k)] = v / 1e9
        for k, v in r["spending"].items():
            out["%s.spending.%s" % (name, k)] = v / 1e9
        if rev:
            out["%s.revenue_total" % name] = sum(rev.values()) / 1e9
        if r["spending"]:
            out["%s.spending_total" % name] = r["spending_total"] / 1e9
        if rev and r["spending"]:
            out["%s.net" % name] = (sum(rev.values()) - r["spending_total"]) / 1e9
    return out


_ctx = _ranges = None


def _init():
    global _ctx, _ranges
    _ctx, _ranges = setup(), load_ranges()


def _job(seed):
    x = draw(_ranges, seed)
    return x, one(_ctx, x)


def quantile(sorted_values, q):
    pos = q * (len(sorted_values) - 1)
    lo = math.floor(pos)
    hi = min(lo + 1, len(sorted_values) - 1)
    return sorted_values[lo] + (sorted_values[hi] - sorted_values[lo]) * (pos - lo)


def ranks(v):
    r = [0] * len(v)
    for i, k in enumerate(sorted(range(len(v)), key=v.__getitem__)):
        r[k] = i
    return r


def rank_correlation(a, b):
    return correlate_ranks(ranks(a), ranks(b))


def correlate_ranks(ra, rb):
    m = (len(ra) - 1) / 2
    d = sum((x - m) ** 2 for x in ra)
    return sum((x - m) * (y - m) for x, y in zip(ra, rb)) / d


def summarise(rows):
    n, res = len(rows), {"draws": len(rows), "outcomes": {}}
    inputs = {k: ranks([x[k] for x, _ in rows]) for k in rows[0][0]}
    for k in rows[0][1]:
        v = [o[k] for _, o in rows]
        s = sorted(v)
        d = {"mean": sum(v) / n, **{"p%d" % (100 * q): quantile(s, q) for q in (0.05, 0.25, 0.5, 0.75, 0.95)}}
        half = quantile(sorted(v[: n // 2]), 0.95), quantile(sorted(v[n // 2:]), 0.95)
        d["p95_halves"] = half                      # two independent halves: how settled the tail is
        if not k.count(".") == 2 and s[0] != s[-1]:
            rv = ranks(v)
            top = sorted(((correlate_ranks(i, rv), p) for p, i in inputs.items()), key=lambda t: -abs(t[0]))[:3]
            d["drivers"] = [[p, round(c, 2)] for c, p in top]
        if k.endswith(".net"):
            d["share_positive"] = sum(x > 0 for x in v) / n
        res["outcomes"][k] = d
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, required=True)
    ap.add_argument("--workers", type=int, required=True)
    ap.add_argument("--out", default=str(data.ROOT / "results" / "ranges.json"))
    z = ap.parse_args()
    with Pool(z.workers, _init) as pool:
        rows = pool.map(_job, range(z.draws), chunksize=max(1, z.draws // (z.workers * 8)))
    with open(z.out, "w") as f:
        json.dump(summarise(rows), f, indent=1)
    print("done", z.draws)
