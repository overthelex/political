"""Revenue and spending rules of the bills, and the side-by-side score."""
import csv
import tomllib
from pathlib import Path

from . import cost
from .data import ROOT

MACRS_5 = (0.20, 0.32, 0.192, 0.1152, 0.1152, 0.0576)  # half-year convention


def load_bills(folder=ROOT / "bills"):
    out = {}
    for p in sorted(Path(folder).glob("*.toml")):
        with open(p, "rb") as f:
            out[p.stem] = tomllib.load(f)
    return out


def tiered_tax(receipts, floor, tiers):
    """Marginal-rate tax on one firm's receipts. tiers: [[upper_bound, rate], ...] above the floor."""
    tax, lower = 0.0, floor
    for upper, rate in tiers:
        if receipts > lower:
            tax += (min(receipts, upper) - lower) * rate
        lower = upper
    return tax


def token_tax_rate(base_rate, unemployment, threshold=0.05, second_threshold=0.07):
    """Casar: add the excess over the threshold; above the second threshold add twice the excess."""
    if unemployment <= threshold:
        return base_rate
    excess = unemployment - threshold
    return base_rate + (2 * excess if unemployment > second_threshold else excess)


def bonus_depreciation_revenue(equipment_by_year, tax_rate, years):
    """Extra tax each year when equipment is written off over 5 years instead of all at once."""
    out = []
    for y in range(years):
        deducted_with_bonus = equipment_by_year[y]
        deducted_without = sum(equipment_by_year[v] * MACRS_5[y - v] for v in range(y + 1) if y - v < len(MACRS_5))
        out.append((deducted_with_bonus - deducted_without) * tax_rate)
    return out


def usage_tax_share_of_sales(dollars_per_million_units, unit_kilobytes, price_per_million_tokens, bytes_per_token=4.0):
    """Kelly usage tax as a share of the sales value of generated text."""
    tokens_per_million_units = 1e6 * unit_kilobytes * 1000 / bytes_per_token
    sales = tokens_per_million_units / 1e6 * price_per_million_tokens
    return dollars_per_million_units / sales


def load_companies(path=ROOT / "data" / "sec" / "companies.csv"):
    with open(path, newline="") as f:
        return {r["ticker"]: r for r in csv.DictReader(f)}


def excess_profits_tax(revenue, income, rate, share_of_receipts):
    """Kelly sec. 203: rate x income above a share of gross receipts."""
    return max(0.0, income - share_of_receipts * revenue) * rate


def unemployment_path(displaced, a):
    """Unemployment rate (U-3) each year: baseline plus the still-unemployed part of the displaced."""
    stay = (1 - a["reemployment"]["weekly_exit_rate"]) ** 52   # share of a year's displaced still jobless a year later
    lm = a["labor_market"]
    stock, out = 0.0, []
    for d in displaced:
        mean_weeks = cost.expected_paid_weeks(a["reemployment"]["weekly_exit_rate"], 52)
        stock = stock * stay + d * mean_weeks / 52
        out.append(lm["baseline_unemployment_rate"] + stock / lm["labor_force"])
    return out


def score(bill, displaced, wage, average_wage, a):
    """Ten-year (horizon) totals for one bill. displaced: new displaced workers per year; wage: their mean annual wage."""
    years = len(displaced)
    ind, ui, ref, tr, re_ = a["ai_industry"], a["unemployment_insurance"], a["ui_reform"], a["training"], a["reemployment"]
    receipts = [ind["us_ai_service_receipts"] * (1 + ind["receipts_growth"]) ** y for y in range(years)]
    unemp = unemployment_path(displaced, a)
    cap = average_wage / 52 * ref["max_benefit_share_of_average_wage"]
    people = sum(displaced)
    revenue, spending, notes = {}, {}, []

    for r in bill.get("revenue", []):
        k = r["kind"]
        if k == "tiered_receipts_tax":
            total = 0.0
            for y in range(years):
                t = sum(tiered_tax(receipts[y] * s, r["floor"], r["tiers"]) for s in ind["firm_shares"])
                total += t * (r["first_year_factor"] if y == 0 else 1.0)
            revenue[k] = total
        elif k == "token_tax":
            u4 = [u + a["labor_market"]["u4_minus_u3"] for u in unemp]
            total = 0.0
            for y in range(years):
                worst = max(u4[max(0, y - 3):y] or [u4[0]])
                total += receipts[y] * token_tax_rate(r["revenue_rate"], worst, r["threshold"], r["second_threshold"])
            revenue[k] = total
        elif k == "ad_tax":
            revenue[k] = sum(ind["us_digital_ad_revenue"] * (1 + ind["ad_revenue_growth"]) ** (y + 1) * ind["ad_covered_share"] * r["rate"]
                             for y in range(years))
        elif k == "usage_tax":
            notes.append("usage tax not scored: on text it is about %.4f%% of sales at $10 per million tokens; needs data volumes for images and video"
                         % (100 * usage_tax_share_of_sales(r["dollars_per_million_units"], r["unit_kilobytes"], 10.0)))
        elif k == "bonus_depreciation":
            n = min(r["years"], years)
            eq = [ind["ai_datacenter_capex"] * (1 + ind["capex_growth"]) ** y * ind["capex_equipment_share"] * ind["taxable_share"] for y in range(n)]
            revenue[k] = sum(bonus_depreciation_revenue(eq, ind["corporate_tax_rate"], n))
        elif k == "excess_profits":
            co = load_companies()
            tax = lambda n: excess_profits_tax(float(co[n]["revenue"]), float(co[n]["operating_income"]), r["rate"], r["share_of_receipts"])
            revenue[k] = years * sum(tax(n) for n in r["companies"])
            notes.append("excess profits tax: " + ", ".join("%s $%.0f billion a year" % (n, tax(n) / 1e9) for n in r["companies"])
                         + "; if also covered, %s would add $%.0f billion a year" % (", ".join(r["companies_uncertain"]), sum(tax(n) for n in r["companies_uncertain"]) / 1e9)
                         + "; no change in company behaviour modelled")
        elif k == "equity_fund":
            revenue[k] = r["sponsor_value"] * r["payout_rate"] * years
            notes.append("fund value is the sponsor's estimate and is held flat; no market reaction modelled")
    total_revenue = sum(revenue.values())

    base_ui = cost.income_support_cost(people, wage, ui["replacement_rate"], ui["max_weekly_benefit"], ui["max_weeks"],
                                       re_["weekly_exit_rate"], ui["recipiency_rate"])
    reform_ui = cost.income_support_cost(people, wage, ref["replacement_rate"], cap, ref["min_weeks"],
                                         re_["weekly_exit_rate"], ref["recipiency_rate"])
    trainees = 0.0
    for s in bill.get("spending", []):
        k = s["kind"]
        if k == "ui_reform":
            spending[k] = reform_ui - base_ui
        elif k == "ui_topup":
            floor = cost.income_support_cost(people, wage, s["state_floor"], cap, ref["min_weeks"], re_["weekly_exit_rate"], ref["recipiency_rate"])
            spending[k] = reform_ui - floor
        elif k == "transition_wages":
            weeks_needed = a["training_timing"]["enroll_week"] + min(tr["weeks"], s["max_program_weeks"]) - ref["min_weeks"]
            weeks = max(0, min(s["extra_weeks"], weeks_needed))
            n = people * ref["recipiency_rate"] * tr["take_up"]
            spending[k] = n * cost.weekly_benefit(wage, ref["replacement_rate"], cap) * weeks
            trainees += n
            notes.append("transition wages: %d extra weeks needed for a %d-week course starting in week %d"
                         % (weeks, tr["weeks"], a["training_timing"]["enroll_week"]))
        elif k == "income_payments":
            weeks = min(a["training_timing"]["enroll_week"] + tr["weeks"], s["max_years"] * 52)
            per_year = [d * tr["take_up"] * s["share_of_prior_income"] * wage / 52 * weeks for d in displaced]
            limit = s["annual_cap"] * (1 - s["admin_share"])
            spending[k] = sum(min(x, limit) for x in per_year)
            if any(x > limit for x in per_year):
                notes.append("payments hit the $%.0f billion yearly authorisation in %d of %d years"
                             % (s["annual_cap"] / 1e9, sum(x > limit for x in per_year), years))
            trainees += people * tr["take_up"]
    left = total_revenue - sum(v for k, v in spending.items() if next(s for s in bill["spending"] if s["kind"] == k)["payer"] == "fund")
    places = None
    if any(s["kind"] == "fund_training" for s in bill.get("spending", [])):
        places = max(0.0, left) / tr["cost_per_trainee"]
    return {"revenue": revenue, "revenue_total": total_revenue, "spending": spending,
            "spending_total": sum(spending.values()), "fund_left": left if revenue else None,
            "training_places": places, "trainees_supported": trainees or None,
            "notes": notes, "unscored": [u["item"] for u in bill.get("unscored", [])]}
