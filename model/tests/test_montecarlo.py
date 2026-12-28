import pytest

from aiwork import bills, data, montecarlo as mc, scenarios


def test_draws_stay_in_range_and_repeat():
    r = mc.load_ranges()
    for seed in range(50):
        x = mc.draw(r, seed)
        assert x == mc.draw(r, seed)
        for p in r:
            assert p["values"][0] <= x[p["key"]] <= p["values"][-1]
            assert p["basis"] in ("evidence", "judgement")


def test_central_point_reproduces_the_report():
    """With every parameter at its assumptions.toml value the draw must equal the point estimate."""
    ctx = mc.setup()
    a = ctx["a"]
    x = {}
    for p in mc.load_ranges():
        if "." in p["key"]:
            b, n = p["key"].split(".")
            x[p["key"]] = a[b][n]
    m = a["scenarios"]["mid"]
    x |= {"displaced_share": m["displaced_share"], "midpoint_year": m["midpoint_year"], "steepness": m["steepness"],
          "excess_profits_factor": 1.0, "sovereign_fund_value": 7e12}
    got = mc.one(ctx, x)
    from aiwork import report
    want = report.run()[0]["scenarios"]["mid"]["bills"]
    for name in want:
        if want[name]["revenue"]:
            assert got[name + ".revenue_total"] == pytest.approx(want[name]["revenue_total"] / 1e9, rel=0.005), name
        if want[name]["spending"]:
            assert got[name + ".spending_total"] == pytest.approx(want[name]["spending_total"] / 1e9, rel=0.005), name


def test_statistics():
    assert mc.quantile([0.0, 1.0, 2.0, 3.0, 4.0], 0.5) == 2.0
    assert mc.quantile([0.0, 10.0], 0.25) == 2.5
    assert mc.rank_correlation([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1.0)
    assert mc.rank_correlation([1, 2, 3, 4], [4, 3, 2, 1]) == pytest.approx(-1.0)
