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
         "response": {"elasticity": 0.5, "jsa_weekly": 80.0},
         "offsets": {"jsa_spending": 1000.0, "uc_share_today": 0.1, "uc_share_extra": 0.4}}
    r = uk.estimate(a, [(8, 12, 520)], extra_job_losses=50, replacement=0.8)
    # half the people claim today (10% saved), half are extra (40% saved): 25% on average
    # 100 people today, doubled because the benefit is four times larger, times 1.5 for job losses
    assert r["caseload"] == pytest.approx(300)
    assert r["gross"] == pytest.approx(300 * 52 * 320)
    assert r["net"] == pytest.approx(300 * 52 * 320 * 0.75 - 1500)


def test_cost_rises_with_losses_length_and_rate():
    base = uk.estimate(A, C)["net"]
    assert uk.estimate(A, C, extra_job_losses=1e5)["net"] > base
    assert uk.estimate(A, C, weeks=13)["net"] < base
    assert uk.estimate(A, C, replacement=0.8)["net"] > base * 1.6
    assert uk.estimate(A, C, case="low")["net"] < base < uk.estimate(A, C, case="high")["net"]


def test_uc_shares_match_their_sources():
    gross = 170e3 * 52 * 260
    fabian, think_labour = 1 - (1.3e9 + 170e6) / gross, 5.1 / 12.0
    assert A["offsets"]["uc_share_extra"] == pytest.approx((fabian + think_labour) / 2, abs=0.01)
    assert A["offsets"]["uc_share_today"] == pytest.approx(7940 / 71505, abs=0.001)


def test_todays_claims_agree_with_the_dwp_caseload():
    observed = sum(n for _, _, n in C) * uk.paid_weeks(C, 26) / 52
    assert observed == pytest.approx(76862, rel=0.12)


def test_extra_losses():
    assert uk.extra_losses(A, "low") < uk.extra_losses(A, "central") < uk.extra_losses(A, "high")
    assert uk.extra_losses(A, "stress") > uk.extra_losses(A, "high")


@pytest.mark.parametrize("start,insurance,gap", [(0, 26, 0), (13, 26, 3), (0, 13, 3), (-4, 13, 0), (13, 13, 16), (20, 13, 16)])
def test_weeks_without_income(start, insurance, gap):
    assert uk.weeks_without_income(start, 16, insurance) == gap
