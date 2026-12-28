"""UK Employment Insurance: caseload, cost and training places. Writes results/uk_employment_insurance.md."""
import csv
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path=ROOT / "uk_assumptions.toml"):
    with open(path, "rb") as f:
        return tomllib.load(f)


def load_claims(path=ROOT / "data/uk/jsa_offflows_by_duration_2025.csv"):
    """[(shortest, longest, claims)] in weeks: claims that ended in the year, by completed length.
    Leaves out claims of one week or less and those recorded as over 260 weeks."""
    total = {}
    with open(path) as f:
        for r in csv.DictReader(f):
            m = re.search(r"over (\d+) and up to (\d+) weeks", r["AGE_DUR_NAME"])
            if m:
                k = (int(m[1]), int(m[2]))
                total[k] = total.get(k, 0) + int(r["OBS_VALUE"] or 0)
    return [(a, b, n) for (a, b), n in sorted(total.items())]


def paid_weeks(claims, max_weeks):
    """Mean weeks paid per claim if the benefit stops at max_weeks; each claim ends mid-way through its band."""
    return sum(n * min((a + b) / 2, max_weeks) for a, b, n in claims) / sum(n for _, _, n in claims)


def estimate(a, claims, extra_job_losses=0.0, replacement=0.5, weeks=26, case="central"):
    """One year in steady state. Claims grow in proportion to redundancies."""
    today = sum(a["labour_market"]["redundancies_per_quarter"])
    observed = sum(n for _, _, n in claims) * paid_weeks(claims, 26) / 52
    award = a["benefit"]["award_at_half_pay"]
    e = a["response"]["elasticity"]
    if case == "central":
        base = observed * (award * replacement / 0.5 / a["response"]["jsa_weekly"]) ** e
    elif case == "high":
        base = a["caseload"]["high"] * (replacement / 0.5) ** e
    else:
        base = a["caseload"]["low"]          # nobody claims because the benefit is larger
    # Universal Credit saved: today's share for people who claim already, a higher one for the extra people
    o = a["offsets"]
    uc = o["uc_share_today"]
    if case == "central" and base > observed:
        uc = (observed * uc + (base - observed) * o["uc_share_extra"]) / base
    growth = (today + extra_job_losses) / today
    scale = growth * paid_weeks(claims, weeks) / paid_weeks(claims, 26)
    caseload = base * scale
    gross = caseload * 52 * award * replacement / 0.5
    net = gross * (1 - uc) - o["jsa_spending"] * scale
    return {"job_losses": today * growth, "caseload": caseload, "gross": gross, "net": net}


def extra_losses(a, scenario):
    return a["displacement"]["per_year"][scenario]


def weeks_without_income(start_week, course_weeks, insurance_weeks):
    """Weeks of a course that fall after the insurance has run out. start_week counts from job loss;
    a negative value means the course starts during the notice period."""
    return max(0, start_week + course_weeks - max(insurance_weeks, start_week))


def report(a, claims):
    bn = lambda x: "%.1f" % (x / 1e9)
    k = lambda x: "{:,}".format(int(round(x, -3)))
    names = [("today, none added", None), ("slow", "low"), ("best guess", "central"), ("worst case", "high"),
             ("stress test", "stress")]
    ex = {n: extra_losses(a, s) if s else 0.0 for n, s in names}
    out = ["# UK Employment Insurance: first estimate", "",
           "Written by `python3 -m aiwork.uk` from `uk_assumptions.toml`. Pounds, autumn 2026 prices, one year.", "",
           "The government has not published a rate, a length or a cost. The main case here is half of previous pay for "
           "six months, the design reported in the press. The number of people starts from real Jobseeker's Allowance claims "
           "that ended in 2025 and is raised because a larger benefit attracts more claims. **The new benefit would differ from that one, so read these as orders of magnitude, not a "
           "forecast.**", "",
           "## Cost at half of previous pay for six months", "",
           "| AI job losses | Redundancies a year | People on the benefit | Gross, bn | Net, bn | Net, low to high, bn |",
           "|---|---|---|---|---|---|"]
    for n, _ in names:
        r, lo, hi = (estimate(a, claims, ex[n], case=c) for c in ("central", "low", "high"))
        out.append("| %s | %s | %s | %s | %s | %s to %s |" % (
            n, k(r["job_losses"]), k(r["caseload"]), bn(r["gross"]), bn(r["net"]), bn(lo["net"]), bn(hi["net"])))
    out += ["", "Net = after savings on Universal Credit and Jobseeker's Allowance. The low end is today's paid Jobseeker's "
            "Allowance caseload with no extra claims; the high end is the Fabian Society's caseload, with Universal Credit "
            "savings no larger than today's. In March 2026 only 11% of people on Jobseeker's Allowance in England and Wales "
            "also received Universal Credit, so replacing their benefit saves little. The central case assumes more overlap "
            "among the extra people who would claim."
            " AI losses are added to today's redundancies; no new jobs "
            "are credited. The first three AI rows use the peak year of scenarios by the Tony Blair Institute: about 60,000 "
            "extra redundancies in the mid-2040s, 100,000 around 2040, 274,000 in the mid-2030s. The stress test is ours: "
            "IPPR's 4.4 million jobs, spread over ten years.", "",
            "## Net cost by design, bn", "", "| Share of pay | Length | Today | Worst case |", "|---|---|---|---|"]
    for rep in (0.5, 0.65, 0.8):
        for w in (13, 26):
            out.append("| %d%% | %d weeks | %s | %s |" % (rep * 100, w, bn(estimate(a, claims, 0, rep, w)["net"]),
                                                       bn(estimate(a, claims, ex["worst case"], rep, w)["net"])))
    out += ["", "No cap beyond the one inside the average award, so the higher rows may be too high. "
            "More claims and longer claims are included.", "",
            "## Training places a year for people displaced by AI", "",
            "| AI job losses | Extra people a year | Places if 21% train | Places if 34% train | Course cost, bn |", "|---|---|---|---|---|"]
    t = a["training"]
    for n, s in names[1:]:
        lo, hi = ex[n] * t["take_up"]["low"], ex[n] * t["take_up"]["high"]
        out.append("| %s | %s | %s | %s | %.2f to %.2f |" % (n, k(ex[n]), k(lo), k(hi),
                   lo * t["cost_per_place"]["low"] / 1e9, hi * t["cost_per_place"]["high"] / 1e9))
    out += ["", "The shares are from Scottish surveys of people made redundant: 21% to 34% trained afterwards. For scale: all Skills Bootcamps in England had {:,} starts in 2023-24.".format(t["bootcamp_starts"]), "",
            "## Does the income last until the course ends?", "",
            "Weeks of a %d-week course left without insurance income." % t["bootcamp_max_weeks"], "",
            "| Course starts | 13 weeks of insurance | 26 weeks of insurance |", "|---|---|---|"]
    for label, s in (("4 weeks before the job ends", -4), ("when the job ends", 0), ("8 weeks after", 8), ("13 weeks after", 13)):
        out.append("| %s | %d | %d |" % (label, weeks_without_income(s, 16, 13), weeks_without_income(s, 16, 26)))
    b = estimate(a, claims)
    out += ["", "In US experiments trainees typically enrolled near the end of the third month. At that pace even six months "
            "of insurance ends before a 16-week course does. Statutory notice in the UK is 1 to 12 weeks, so starting "
            "during notice is possible for many people.", "",
            "## Comparison with published estimates", "",
            "| Source | Design | People | Net cost, bn |", "|---|---|---|---|",
            "| This model, today | 50%%, 6 months | %s | %s |" % (k(b["caseload"]), bn(b["net"])),
            "| Resolution Foundation, 2023 | 65%, 6 months, capped at median pay | 93,000 | 0.9 |",
            "| Fabian Society, 2023 | 50%, 6 months, people on Universal Credit also gain | 330,000 | 1.8 |",
            "| Think Labour, 2026 | 80%, 6 months, includes ill health, everyone claims | not given | 4.0 |",
            "| Press reports, December 2026 | about half of pay, 6 months | not given | over 1 |", "",
            "The caseload is a fair check on the Fabian Society's other option, 170,000 people when Universal Credit claimants "
            "get no extra reward: ours starts from claims records and a US study, theirs from a household survey. The net costs "
            "are not fully independent, because the Universal Credit savings for extra claimants come from the Fabian and Think Labour papers. The Fabian "
            "figure in the table is higher mainly because many Universal Credit claimants would also claim; if the "
            "government chooses that route, use it, not ours.", "",
            "## Main gaps", "",
            "- How many more people would claim a larger benefit. This moves the cost most. The only direct measurement is "
            "American and covers much smaller changes.",
            "- The AI scenarios describe peak years well ahead. In June 2026 about half of firms told the ONS that AI had not changed their headcount, and under 7% in any size group reported a cut. Costs in the next few years would be nearer the first row.",
            "- The claims data include people who left work for other reasons, and a few who get National Insurance credits only "
            "(under 3% had a nil payment in March 2026; the amount was unknown for another 10%).",
            "- How far the extra claimants would overlap with Universal Credit. If no more than today, the cost is near the high end.",
            "- Claims are assumed to grow in step with redundancies.",
            "- Pay of the people affected. Office jobs exposed to AI may pay more or less than the average used here.",
            "- Effect of training on work and pay is not included, so this shows costs, not value for money.",
            "- Self-employed people and those who leave work through ill health are not covered.", ""]
    return "\n".join(out)


if __name__ == "__main__":
    text = report(load(), load_claims())
    (ROOT / "results" / "uk_employment_insurance.md").write_text(text)
    print(text)
