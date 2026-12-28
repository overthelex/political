import pytest

from aiwork import uk

A = uk.load()
C = uk.load_claims()


def test_paid_weeks_by_hand():
    c = [(2, 4, 10), (26, 39, 30)]
    assert uk.paid_weeks(c, 26) == pytest.approx((10 * 3 + 30 * 26) / 40)
    assert uk.paid_weeks(c, 13) == pytest.approx((10 * 3 + 30 * 13) / 40)


def test_claims_file():
    assert all(a >= 1 and b <= 260 for a, b, _ in C)
    # total less the two groups left out; the source rounds each figure to 5
    assert sum(n for _, _, n in C) == pytest.approx(431955 - 153815 - 11750, abs=10)


def test_cost_by_hand():
    a = {"labour_market": {"redundancies_per_quarter": [25] * 4}, "benefit": {"award_at_half_pay": 200.0},
         "offsets": {"net_share": {"central": 0.4}}}
    r = uk.estimate(a, [(8, 12, 520)], extra_job_losses=50, replacement=0.8)
    assert r["caseload"] == pytest.approx(150)
    assert r["gross"] == pytest.approx(150 * 52 * 320)
    assert r["net"] == pytest.approx(150 * 52 * 320 * 0.4)


def test_cost_rises_with_losses_length_and_rate():
    base = uk.estimate(A, C)["net"]
    assert uk.estimate(A, C, extra_job_losses=1e5)["net"] > base
    assert uk.estimate(A, C, weeks=13)["net"] < base
    assert uk.estimate(A, C, replacement=0.8)["net"] == pytest.approx(base * 1.6)
    assert uk.estimate(A, C, case="low")["net"] < base < uk.estimate(A, C, case="high")["net"]


def test_central_caseload_is_near_the_observed_stock():
    assert 56e3 < uk.estimate(A, C)["caseload"] < 81e3


def test_extra_losses():
    assert uk.extra_losses(A, "low") < uk.extra_losses(A, "central") < uk.extra_losses(A, "high")
    assert uk.extra_losses(A, "stress") == pytest.approx(A["labour_market"]["employees"] * 0.14 / 10, rel=0.01)


@pytest.mark.parametrize("start,insurance,gap", [(0, 26, 0), (13, 26, 3), (0, 13, 3), (-4, 13, 0), (13, 13, 16), (20, 13, 16)])
def test_weeks_without_income(start, insurance, gap):
    assert uk.weeks_without_income(start, 16, insurance) == gap
