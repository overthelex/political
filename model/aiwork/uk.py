"""UK Employment Insurance: caseload, cost and training places. Writes results/uk_employment_insurance.md."""
import tomllib
from pathlib import Path

from .cost import expected_paid_weeks

ROOT = Path(__file__).resolve().parent.parent


def load(path=ROOT / "uk_assumptions.toml"):
    with open(path, "rb") as f:
        return tomllib.load(f)


def estimate(a, extra_job_losses=0.0, replacement=0.5, weeks=26, case="central"):
    """One year in steady state. case picks low/central/high for claims, job finding and offsets."""
    losses = sum(a["labour_market"]["redundancies_per_quarter"]) + extra_job_losses
    claims = losses * a["claims"]["eligible_and_claiming"][case]
    paid_weeks = expected_paid_weeks(a["claims"]["weekly_exit_rate"][case], weeks)
    award = a["benefit"]["award_at_half_pay"] * replacement / 0.5
    gross = claims * paid_weeks * award
    return {"job_losses": losses, "claims": claims, "caseload": claims * paid_weeks / 52,
            "gross": gross, "net": gross * a["offsets"]["net_share"][case]}


def extra_losses(a, scenario):
    return a["displacement"]["per_year"][scenario]


def weeks_without_income(start_week, course_weeks, insurance_weeks):
    """Weeks of a course that fall after the insurance has run out. start_week counts from job loss;
    a negative value means the course starts during the notice period."""
    return max(0, start_week + course_weeks - max(insurance_weeks, start_week))


def report(a):
    bn = lambda x: "%.1f" % (x / 1e9)
    k = lambda x: "{:,}".format(int(round(x, -3)))
    names = [("today, none added", None), ("slow", "low"), ("best guess", "central"), ("worst case", "high"),
             ("stress test", "stress")]
    ex = {n: extra_losses(a, s) if s else 0.0 for n, s in names}
    out = ["# UK Employment Insurance: first estimate", "",
           "Written by `python3 -m aiwork.uk` from `uk_assumptions.toml`. Pounds, autumn 2026 prices, one year.", "",
           "The government has not published a rate, a length or a cost. The main case here is half of previous pay for "
           "six months, the design reported in the press. **Several inputs are our judgement, so read these as orders of "
           "magnitude, not a forecast.**", "",
           "## Cost at half of previous pay for six months", "",
           "| AI job losses | Redundancies a year | People on the benefit | Gross, bn | Net, bn | Net, low to high, bn |",
           "|---|---|---|---|---|---|"]
    for n, _ in names:
        r, lo, hi = (estimate(a, ex[n], case=c) for c in ("central", "low", "high"))
        out.append("| %s | %s | %s | %s | %s | %s to %s |" % (
            n, k(r["job_losses"]), k(r["caseload"]), bn(r["gross"]), bn(r["net"]), bn(lo["net"]), bn(hi["net"])))
    out += ["", "Net = after savings on Universal Credit and Jobseeker's Allowance. The range moves claiming, job finding "
            "and savings together, so it is wide on purpose. AI losses are added to today's redundancies; no new jobs "
            "are credited. The first three AI rows use the peak year of scenarios by the Tony Blair Institute: about 60,000 "
            "extra redundancies in the mid-2040s, 100,000 around 2040, 274,000 in the mid-2030s. The stress test is ours: "
            "14% of jobs in ten years, the top of a US range.", "",
            "## Net cost by design, bn", "", "| Share of pay | Length | Today | Worst case |", "|---|---|---|---|"]
    for rep in (0.5, 0.65, 0.8):
        for w in (13, 26):
            out.append("| %d%% | %d weeks | %s | %s |" % (rep * 100, w, bn(estimate(a, 0, rep, w)["net"]),
                                                       bn(estimate(a, ex["worst case"], rep, w)["net"])))
    out += ["", "No cap beyond the one inside the average award, and no change in behaviour: a more generous benefit "
            "would probably lengthen claims, so the higher rows are more likely too low.", "",
            "## Training places a year for people displaced by AI", "",
            "| AI job losses | Extra people a year | Places if 20% train | Places if 50% train | Course cost, bn |", "|---|---|---|---|---|"]
    t = a["training"]
    for n, s in names[1:]:
        lo, hi = ex[n] * t["take_up"]["low"], ex[n] * t["take_up"]["high"]
        out.append("| %s | %s | %s | %s | %.2f to %.2f |" % (n, k(ex[n]), k(lo), k(hi),
                   lo * t["cost_per_place"]["low"] / 1e9, hi * t["cost_per_place"]["high"] / 1e9))
    out += ["", "For scale: all Skills Bootcamps in England had {:,} starts in 2023-24.".format(t["bootcamp_starts"]), "",
            "## Does the income last until the course ends?", "",
            "Weeks of a %d-week course left without insurance income." % t["bootcamp_max_weeks"], "",
            "| Course starts | 13 weeks of insurance | 26 weeks of insurance |", "|---|---|---|"]
    for label, s in (("4 weeks before the job ends", -4), ("when the job ends", 0), ("8 weeks after", 8), ("13 weeks after", 13)):
        out.append("| %s | %d | %d |" % (label, weeks_without_income(s, 16, 13), weeks_without_income(s, 16, 26)))
    b = estimate(a)
    out += ["", "In US experiments trainees typically enrolled near the end of the third month. At that pace even six months "
            "of insurance ends before a 16-week course does. Statutory notice in the UK is 1 to 12 weeks, so starting "
            "during notice is possible for many people.", "",
            "## Comparison with published estimates", "",
            "| Source | Design | People | Net cost, bn |", "|---|---|---|---|",
            "| This model, today | 50%%, 6 months, redundancies only | %s | %s |" % (k(b["caseload"]), bn(b["net"])),
            "| Resolution Foundation, 2023 | 65%, 6 months, capped at median pay | 93,000 | 0.9 |",
            "| Fabian Society, 2023 | 50%, 6 months, people on Universal Credit also gain | 330,000 | 1.8 |",
            "| Think Labour, 2026 | 80%, 6 months, includes ill health, everyone claims | not given | 4.0 |",
            "| Press reports, December 2026 | about half of pay, 6 months | not given | over 1 |", "",
            "The caseload matches the Resolution Foundation's, but that is a weak test: we chose the claiming and job-finding "
            "inputs, and the savings share partly comes from the same report. The Fabian estimate is higher mainly because "
            "many Universal Credit claimants would also claim; if the government chooses that route, use it, not ours.", "",
            "## Main gaps", "",
            "- How many people made redundant would qualify and claim. This drives the cost most, and it is our guess.",
            "- The AI scenarios are one institute's, and they describe peak years well ahead. Costs in the next few years would be nearer the first row.",
            "- Pay of the people affected. Office jobs exposed to AI may pay more or less than the average used here.",
            "- Effect of training on work and pay is not included, so this shows costs, not value for money.",
            "- Self-employed people and those who leave work through ill health are not covered.", ""]
    return "\n".join(out)


if __name__ == "__main__":
    text = report(load())
    (ROOT / "results" / "uk_employment_insurance.md").write_text(text)
    print(text)
