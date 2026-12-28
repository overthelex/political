"""Cost primitives shared by every bill: unemployment spells, benefits, training."""


def expected_paid_weeks(weekly_exit_rate, max_weeks):
    """Mean number of benefit weeks when a person leaves unemployment with a fixed weekly chance
    and benefits stop after max_weeks. A week is paid if the person is still unemployed at its start."""
    if max_weeks <= 0:
        return 0.0
    if weekly_exit_rate <= 0:
        return float(max_weeks)
    q = 1.0 - weekly_exit_rate
    return (1.0 - q ** max_weeks) / weekly_exit_rate


def weekly_benefit(annual_wage, replacement_rate, max_weekly_benefit=None):
    b = annual_wage / 52.0 * replacement_rate
    return b if max_weekly_benefit is None else min(b, max_weekly_benefit)


def income_support_cost(people, annual_wage, replacement_rate, max_weekly_benefit, max_weeks,
                        weekly_exit_rate, recipiency_rate=1.0):
    """Benefits paid to a group of newly unemployed people with the same wage."""
    return (people * recipiency_rate
            * weekly_benefit(annual_wage, replacement_rate, max_weekly_benefit)
            * expected_paid_weeks(weekly_exit_rate, max_weeks))


def training_cost(people, take_up, cost_per_trainee):
    return people * take_up * cost_per_trainee


def training_stipend_cost(people, take_up, annual_wage, replacement_rate, max_weekly_benefit, weeks):
    """Income paid for the whole programme to those who enrol (no one leaves for a job mid-course)."""
    return people * take_up * weekly_benefit(annual_wage, replacement_rate, max_weekly_benefit) * weeks
