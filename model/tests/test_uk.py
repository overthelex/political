import pytest

from aiwork import uk

A = uk.load()


def test_gross_cost_by_hand():
    a = {"labour_market": {"redundancies_per_quarter": [25, 25, 25, 25], "employees": 1000},
         "claims": {"eligible_and_claiming": {"central": 0.5}, "weekly_exit_rate": {"central": 0.0}},
         "benefit": {"award_at_half_pay": 200.0}, "offsets": {"net_share": {"central": 0.4}}}
    r = uk.estimate(a, extra_job_losses=20, replacement=0.8, weeks=10)
    assert r["claims"] == 60
    assert r["gross"] == pytest.approx(60 * 10 * 320)
    assert r["net"] == pytest.approx(60 * 10 * 320 * 0.4)


def test_cost_rises_with_losses_length_and_rate():
    base = uk.estimate(A)["net"]
    assert uk.estimate(A, extra_job_losses=1e5)["net"] > base
    assert uk.estimate(A, weeks=13)["net"] < base
    assert uk.estimate(A, replacement=0.8)["net"] == pytest.approx(base * 1.6)
    assert uk.estimate(A, case="low")["net"] < base < uk.estimate(A, case="high")["net"]


def test_extra_losses():
    assert uk.extra_losses(A, "low") < uk.extra_losses(A, "central") < uk.extra_losses(A, "high")
    assert uk.extra_losses(A, "stress") == pytest.approx(A["labour_market"]["employees"] * 0.14 / 10, rel=0.01)


@pytest.mark.parametrize("start,insurance,gap", [(0, 26, 0), (13, 26, 3), (0, 13, 3), (-4, 13, 0), (13, 13, 16), (20, 13, 16)])
def test_weeks_without_income(start, insurance, gap):
    assert uk.weeks_without_income(start, 16, insurance) == gap
