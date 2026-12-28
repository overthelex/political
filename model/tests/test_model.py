import math
import zipfile

import pytest

from aiwork import cost, data, scenarios


def make_xlsx(path, rows):
    """Tiny .xlsx with inline strings and numbers, enough to exercise read_xlsx."""
    def ref(i, j):
        return "%s%d" % (chr(65 + j), i + 1)
    body = ""
    for i, row in enumerate(rows):
        cells = ""
        for j, v in enumerate(row):
            if v == "":
                continue  # skipped cell: reader must keep column positions
            if isinstance(v, (int, float)):
                cells += '<c r="%s"><v>%s</v></c>' % (ref(i, j), v)
            else:
                cells += '<c r="%s" t="inlineStr"><is><t>%s</t></is></c>' % (ref(i, j), v)
        body += '<row r="%d">%s</row>' % (i + 1, cells)
    xml = ('<?xml version="1.0"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
           "<sheetData>%s</sheetData></worksheet>" % body)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("xl/worksheets/sheet1.xml", xml)


OEWS_ROWS = [
    ["AREA", "NAICS", "OCC_CODE", "OCC_TITLE", "O_GROUP", "TOT_EMP", "A_MEAN"],
    ["99", "000000", "00-0000", "All Occupations", "total", 150000000, 65000],
    ["99", "000000", "23-0000", "Legal Occupations", "major", 1200000, 130000],
    ["99", "000000", "23-2011", "Paralegals and Legal Assistants", "detailed", 350000, 66000],
    ["99", "000000", "23-1011", "Lawyers", "detailed", 730000, "#"],
    ["99", "000000", "99-9999", "Suppressed", "detailed", "**", 50000],
    ["99", "", "47-2061", "Construction Laborers", "detailed", 1000000, 48000],
]


def test_load_oews_xlsx(tmp_path):
    p = tmp_path / "national.xlsx"
    make_xlsx(p, OEWS_ROWS)
    occ = {o.soc: o for o in data.load_oews(p)}
    assert set(occ) == {"23-2011", "23-1011"}       # totals, suppressed and non-cross-industry rows dropped
    assert occ["23-2011"].employment == 350000 and occ["23-2011"].annual_mean_wage == 66000
    assert occ["23-1011"].annual_mean_wage is None  # top-coded wage


def test_load_oews_csv(tmp_path):
    p = tmp_path / "national.csv"
    p.write_text("\n".join(",".join(str(c) for c in r) for r in OEWS_ROWS))
    assert {o.soc for o in data.load_oews(p)} == {"23-2011", "23-1011"}


def test_exposure_real_file():
    e = data.load_exposure()
    assert len(e) == 798
    assert all(0.0 <= v <= 1.0 for v in e.values())
    assert set(e) >= {"23-2011", "47-2061"}
    assert e["23-2011"] > e["47-2061"]              # paralegals more exposed than construction laborers


def test_exposure_averages_subcodes(tmp_path):
    p = tmp_path / "e.csv"
    p.write_text("O*NET-SOC Code,Title,dv_rating_beta\n11-1011.00,A,0.2\n11-1011.03,B,0.6\n")
    assert data.load_exposure(p) == {"11-1011": pytest.approx(0.4)}


def test_assumptions_have_status_and_source():
    a = data.load_assumptions()
    leaves = [v for k, v in a.items() if k != "scenarios"] + list(a["scenarios"].values())
    assert all(x["status"] in ("placeholder", "unverified", "sourced") and x["source"] for x in leaves)
    assert set(a["scenarios"]) == {"low", "mid", "high"}


def test_adoption_curve():
    s = scenarios.Scenario.from_assumptions("mid", data.load_assumptions())
    vals = [scenarios.adoption(s, y) for y in range(0, s.horizon_years + 1)]
    assert vals[0] == 0.0 and vals[-1] == 1.0
    assert all(b > a for a, b in zip(vals, vals[1:]))


def test_displacement_adds_up():
    s = scenarios.Scenario("t", intensity=0.1, horizon_years=5, midpoint_year=2.5, steepness=1.0)
    matched = [(data.Occupation("a", "A", 1000, 50000), 0.5), (data.Occupation("b", "B", 2000, 40000), 0.25)]
    per_year = scenarios.displaced_by_year(s, matched)
    assert len(per_year) == 5 and all(x > 0 for x in per_year)
    assert sum(per_year) == pytest.approx(100.0)     # (1000*0.5 + 2000*0.25) * 0.1
    assert scenarios.displaced_by_occupation(s, matched) == {"a": pytest.approx(50.0), "b": pytest.approx(50.0)}


def test_join_reports_missing():
    occ = [data.Occupation("a", "A", 1, None), data.Occupation("z", "Z", 1, None)]
    matched, missing = data.join(occ, {"a": 0.3})
    assert [(o.soc, e) for o, e in matched] == [("a", 0.3)] and [o.soc for o in missing] == ["z"]


@pytest.mark.parametrize("rate,weeks", [(0.035, 26), (0.2, 10), (0.5, 3)])
def test_expected_paid_weeks_matches_direct_sum(rate, weeks):
    direct = sum((1 - rate) ** w for w in range(weeks))
    assert cost.expected_paid_weeks(rate, weeks) == pytest.approx(direct)


def test_expected_paid_weeks_edges():
    assert cost.expected_paid_weeks(0.0, 26) == 26.0
    assert cost.expected_paid_weeks(1.0, 26) == 1.0  # everyone is paid the first week, then gone
    assert cost.expected_paid_weeks(0.1, 0) == 0.0


def test_benefit_cap_and_costs():
    assert cost.weekly_benefit(52000, 0.4) == pytest.approx(400.0)
    assert cost.weekly_benefit(104000, 0.4, 500.0) == 500.0
    c = cost.income_support_cost(100, 52000, 0.4, 500.0, 26, 0.0, recipiency_rate=0.5)
    assert c == pytest.approx(100 * 0.5 * 400.0 * 26)
    assert cost.training_cost(100, 0.25, 8000.0) == pytest.approx(200000.0)
    assert cost.training_stipend_cost(100, 0.25, 52000, 0.4, None, 12) == pytest.approx(25 * 400.0 * 12)
    assert math.isfinite(c)


def test_real_oews_file_matches_published_total():
    try:
        p = data.find_oews()
    except FileNotFoundError:
        pytest.skip("OEWS file not downloaded")
    head, *rows = data.read_xlsx(p)
    total = [float(r[head.index("TOT_EMP")]) for r in rows if r[head.index("O_GROUP")] == "total"][0]
    occ = data.load_oews(p)
    assert sum(o.employment for o in occ) == pytest.approx(total, rel=0.001)  # detailed rows add up to the total
    matched, missing = data.join(occ, data.load_exposure())
    assert sum(o.employment for o, _ in matched) / total > 0.9                # exposure covers most employment


def test_fill_missing_groups_and_residuals():
    O = data.Occupation
    occ = [O("31-1120", "Home Health and Personal Care Aides", 100.0, 1.0), O("31-1131", "Nursing Assistants", 50.0, 1.0),
           O("31-1199", "Aides, All Other", 10.0, 1.0), O("99-9999", "Unknown", 5.0, 1.0)]
    ex = {"31-1121": 0.2, "31-1122": 0.4, "31-1131": 0.1}
    matched, missing = data.join(occ, ex)
    filled, still = data.fill_missing(missing, ex, occ)
    got = {o.soc: (round(e, 6), m) for o, e, m in filled}
    assert got["31-1120"] == (0.3, "group")                 # 31-1131 is published on its own, so it is not a part
    assert got["31-1199"] == (round((0.2 + 0.4 + 0.1) / 3, 6), "residual")
    assert [o.soc for o in still] == ["99-9999"]


def test_observed_ui_figures_match_assumptions():
    from aiwork import observed
    o = observed.ui_observed()
    a = data.load_assumptions()["ui_observed"]
    assert o["months"] == 12
    for k in ("average_weekly_benefit", "average_weeks_paid", "exhaustion_rate", "recipiency_paid", "recipiency_claimed"):
        assert o[k] == pytest.approx(a[k], rel=0.01), k


def test_scenario_intensity_matches_published_share():
    a = data.load_assumptions()
    occ = data.load_oews(data.find_oews())
    ex = data.load_exposure(measure=a["exposure"]["measure"])
    direct, rest = data.join(occ, ex)
    pairs = direct + [(o, e) for o, e, _ in data.fill_missing(rest, ex, occ)[0]]
    total = sum(o.employment for o in occ)
    for name, s in a["scenarios"].items():
        lost = sum(scenarios.displaced_by_year(scenarios.Scenario.from_assumptions(name, a), pairs))
        assert lost / total == pytest.approx(s["displaced_share"], rel=0.005), name
