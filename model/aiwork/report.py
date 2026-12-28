"""Point estimates for every bill under the three scenarios -> results/point_estimates.md.

Plain arithmetic on one set of assumptions (well under a second). The ranges (many draws of the
assumptions) are a separate job for the servers.
"""
from . import bills, data, scenarios


def run():
    a = data.load_assumptions()
    occ = data.load_oews(data.find_oews())
    exposure = data.load_exposure(measure=a["exposure"]["measure"])
    direct, unmatched = data.join(occ, exposure)
    filled, missing = data.fill_missing(unmatched, exposure, occ)
    matched = direct + [(o, e) for o, e, _ in filled]
    total_emp = sum(o.employment for o in occ)
    average_wage = sum(o.employment * o.annual_mean_wage for o in occ if o.annual_mean_wage) / sum(
        o.employment for o in occ if o.annual_mean_wage)
    weight = sum(o.employment * e for o, e in matched if o.annual_mean_wage)
    wage = sum(o.employment * e * o.annual_mean_wage for o, e in matched if o.annual_mean_wage) / weight
    th = a["targeting"]["exposure_threshold"]
    targets = [(o, e) for o, e in matched if e >= th]
    all_bills = bills.load_bills()
    out = {"meta": {"occupations": len(occ), "employment": total_emp, "matched": len(direct), "missing": len(missing),
                    "grouped": sum(m == "group" for *_, m in filled), "imputed": sum(m == "residual" for *_, m in filled),
                    "imputed_employment": sum(o.employment for o, _, m in filled if m == "residual"),
                    "average_wage": average_wage, "displaced_wage": wage, "targets": len(targets),
                    "target_employment": sum(o.employment for o, _ in targets), "threshold": th}, "scenarios": {}}
    for name in ("low", "mid", "high"):
        s = scenarios.Scenario.from_assumptions(name, a)
        displaced = scenarios.displaced_by_year(s, matched)
        unemp = bills.unemployment_path(displaced, a)
        out["scenarios"][name] = {"displaced": displaced, "unemployment_peak": max(unemp),
                                  "bills": {k: bills.score(b, displaced, wage, average_wage, a) for k, b in all_bills.items()}}
    return out, all_bills, a


def bn(x):
    return "n/a" if x is None else "%.0f" % (x / 1e9)


def write(path=data.ROOT / "results" / "point_estimates.md"):
    out, all_bills, a = run()
    m = out["meta"]
    L = ["# Point estimates: six bills, three scenarios", "",
         "**Illustrative only.** The size of displacement and the training figures now come from published sources, but AI receipts and their growth, which drive most revenue figures, are still unverified, and each bill is scored only in part (see \"Not scored\"). Do not cite these figures. They show that the model runs end to end and what it will compare.",
         "", "Totals over 10 years, in billions of dollars, not discounted, not adjusted for inflation.", "",
         "## Inputs", "",
         "- Employment: %d occupations, %.1f million jobs (OEWS, May 2025)." % (m["occupations"], m["employment"] / 1e6),
         "- Exposure scores: %d occupations matched directly; %d are groups of detailed codes and take the mean of their parts; %d \"All Other\" occupations (%.1f million jobs) have no score and take the mean of their broad group, which is an imputation; %d have none and count as zero." % (m["matched"], m["grouped"], m["imputed"], m["imputed_employment"] / 1e6, m["missing"]),
         "- Mean annual wage: $%s for all jobs, $%s for displaced jobs (weighted by exposure)." % (format(round(m["average_wage"]), ","), format(round(m["displaced_wage"]), ",")),
         "- Retraining targets (exposure of %.2f or more): %d occupations, %.1f million jobs." % (m["threshold"], m["targets"], m["target_employment"] / 1e6),
         "", "## Scenarios", "", "| Scenario | Share of jobs displaced | Displaced over 10 years | Peak year | Peak unemployment rate |", "|---|---|---|---|---|"]
    for name, sc in out["scenarios"].items():
        d = sc["displaced"]
        L.append("| %s | %.0f%% | %.1f million | %.1f million | %.1f%% |" % (name, 100 * a["scenarios"][name]["displaced_share"], sum(d) / 1e6, max(d) / 1e6, 100 * sc["unemployment_peak"]))
    for name, sc in out["scenarios"].items():
        L += ["", "## Scenario: %s" % name, "", "| Bill | Revenue scored | Spending scored | Revenue minus spending | Training places the rest pays for |", "|---|---|---|---|---|"]
        for k, b in all_bills.items():
            s = sc["bills"][k]
            places = "n/a" if s["training_places"] is None else "%.1f million" % (s["training_places"] / 1e6)
            L.append("| %s (%s) | %s | %s | %s | %s |" % (b["sponsor"].split(",")[0], b["number"].split(",")[0], bn(s["revenue_total"]) if s["revenue"] else "none scored", bn(s["spending_total"]) if s["spending"] else "none scored", bn(s["revenue_total"] - s["spending_total"]) if s["revenue"] else "n/a", places))
    L += ["", "## Detail and limits by bill (middle scenario)"]
    for k, b in all_bills.items():
        s = out["scenarios"]["mid"]["bills"][k]
        L += ["", "### %s: %s" % (b["sponsor"], b["name"]), "", "%s. Text: `%s`. Read: %s." % (b["number"], b["text"], b["read"]), ""]
        for kind, v in s["revenue"].items():
            L.append("- Revenue, %s: $%s billion." % (kind.replace("_", " "), bn(v)))
        for kind, v in s["spending"].items():
            payer = next(x for x in b["spending"] if x["kind"] == kind)["payer"]
            L.append("- Spending, %s (paid by %s): $%s billion." % (kind.replace("_", " "), payer, bn(v)))
        for n in s["notes"]:
            L.append("- Note: %s." % n)
        for u in s["unscored"]:
            L.append("- Not scored: %s." % u)
    path.parent.mkdir(exist_ok=True)
    path.write_text("\n".join(L) + "\n")
    return path


if __name__ == "__main__":
    print(write())
