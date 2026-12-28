import pytest

from aiwork import bills, data


def test_all_bills_load_and_name_their_text():
    b = bills.load_bills()
    assert set(b) == {"casar", "kelly", "sanders", "schatz", "warner", "wyden"}
    for x in b.values():
        assert (data.ROOT.parent / x["text"]).exists()      # the primary text is in the repo
        assert x["read"] and x["number"]
        assert all("note" in c for c in x.get("revenue", []) + x.get("spending", []))


def test_tiered_tax_schatz_rates():
    t = bills.load_bills()["schatz"]["revenue"][0]
    f = lambda r: bills.tiered_tax(r, t["floor"], t["tiers"])
    assert f(40e6) == 0.0
    assert f(50e6) == 0.0
    assert f(150e6) == pytest.approx(100e6 * 0.04)
    assert f(1e9) == pytest.approx(450e6 * 0.04 + 500e6 * 0.06)
    assert f(10e9) == pytest.approx(450e6 * 0.04 + 4.5e9 * 0.06 + 5e9 * 0.08)


def test_token_tax_rate_casar():
    assert bills.token_tax_rate(0.03, 0.045) == pytest.approx(0.03)
    assert bills.token_tax_rate(0.03, 0.05) == pytest.approx(0.03)
    assert bills.token_tax_rate(0.03, 0.06) == pytest.approx(0.04)      # plus the 1 point over 5%
    assert bills.token_tax_rate(0.03, 0.08) == pytest.approx(0.09)      # plus twice the 3 points over 5%


def test_bonus_depreciation_is_timing_only():
    # One year of purchases: more tax in year 1, less later, zero over the full write-off life.
    eq = [100.0, 0, 0, 0, 0, 0]
    r = bills.bonus_depreciation_revenue(eq, 0.21, 6)
    assert r[0] == pytest.approx(0.21 * 80.0)
    assert all(x < 0 for x in r[1:])
    assert sum(r) == pytest.approx(0.0)
    assert sum(bills.MACRS_5) == pytest.approx(1.0)


def test_usage_tax_is_tiny_on_text():
    # 1,000,000 units x 10 KB = 10 GB = 2.5 billion tokens = $25,000 of sales at $10 per million tokens.
    assert bills.usage_tax_share_of_sales(1.10, 10, 10.0) == pytest.approx(1.10 / 25000)


def test_score_runs_on_synthetic_inputs():
    a = data.load_assumptions()
    displaced = [1e5] * 10
    for name, b in bills.load_bills().items():
        s = bills.score(b, displaced, 60000.0, 70000.0, a)
        assert s["spending_total"] >= 0 and s["revenue_total"] >= 0
        assert all(v >= 0 for v in s["spending"].values()), name
    w = bills.score(bills.load_bills()["wyden"], displaced, 60000.0, 70000.0, a)
    assert w["spending"]["transition_wages"] == 0.0     # 12-week course from week 8 ends before week 26


def test_unemployment_path_rises_with_displacement():
    a = data.load_assumptions()
    flat = bills.unemployment_path([0.0] * 5, a)
    up = bills.unemployment_path([2e6] * 5, a)
    assert flat == [pytest.approx(a["labor_market"]["baseline_unemployment_rate"])] * 5
    assert all(u > f for u, f in zip(up, flat)) and up[-1] >= up[0]


def test_excess_profits_tax():
    assert bills.excess_profits_tax(100.0, 66.0, 0.5, 0.4) == pytest.approx(13.0)
    assert bills.excess_profits_tax(100.0, 33.0, 0.5, 0.4) == 0.0
    co = bills.load_companies()
    assert all(float(r["revenue"]) > 0 for r in co.values())
    k = next(r for r in bills.load_bills()["kelly"]["revenue"] if r["kind"] == "excess_profits")
    assert set(k["companies"] + k["companies_uncertain"]) <= set(co)


def test_firm_shares_sum_to_one():
    assert sum(data.load_assumptions()["ai_industry"]["firm_shares"]) == pytest.approx(1.0)
