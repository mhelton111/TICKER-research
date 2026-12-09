"""Integrated LLY valuation-to-portfolio decision engine.

This system deliberately reuses Project 1's DCF and Project 2's saved ETF
history. It is educational analysis, not investment advice.
"""
from __future__ import annotations
import csv, json
from itertools import product
from math import sqrt
from random import Random
from pathlib import Path
from corporate_model import BASE_CASE, build, valuation

ROOT = Path(__file__).resolve().parent
ETF_PATH = ROOT / "data" / "etf_prices_through_2026-10-19.csv"
AI_PATH = ROOT / "data" / "ai_pilot_review.json"
MARKET_PATH = ROOT / "data" / "lly_market_2026-12-08.json"
JUDGMENT_PATH = ROOT / "data" / "analyst_judgment.json"
RESEARCH_CONTEXT_PATH = ROOT / "data" / "research_context.json"
ETF_NAMES = ("BIL", "IEF", "LQD", "VTI", "XLV")
RESERVE = ("BIL", "IEF")
ISSUER_LIMIT = .08
FIVE_DAY_LIQUIDITY_MINIMUM = .90
FORWARD_RETURN_HAIRCUT = .01
ANNUAL_COST_DRAG = .0025
# Explicit course-case operational convention; not a live market-liquidity measurement.
FIVE_DAY_LIQUID_SLEEVES = set(ETF_NAMES) | {"LLY"}

def market_record():
    return json.loads(MARKET_PATH.read_text(encoding="utf-8"))

def ai_review():
    return json.loads(AI_PATH.read_text(encoding="utf-8"))

def analyst_judgment():
    """Analyst-authored decision judgment; not a substitute for public evidence."""
    return json.loads(JUDGMENT_PATH.read_text(encoding="utf-8"))

def research_context():
    """Saved, source-bounded context for the optional research chat."""
    return json.loads(RESEARCH_CONTEXT_PATH.read_text(encoding="utf-8"))

def validate_ai(review, cutoff="2026-12-09"):
    """Guard the manual/API AI output; invalid output has no portfolio authority."""
    required = {"as_of", "recommended_cap", "risk_flags", "citations", "my_disposition"}
    if not required <= set(review): return False, "AI review is missing a required field."
    if review["as_of"] > cutoff: return False, "AI review uses information after the decision boundary."
    if review["recommended_cap"] not in (0, .025, .05): return False, "AI recommendation is outside the 0/2.5/5% policy grid."
    if not review["citations"] or any(not item.get("url") or not item.get("filing_date") or not item.get("accession") for item in review["citations"]):
        return False, "Every AI claim requires a dated public citation."
    if review["my_disposition"] not in ("accepted", "corrected", "rejected"):
        return False, "Human disposition is required."
    return True, "AI review passed citation, date, grid, and human-disposition guards."

def etf_estimates():
    with ETF_PATH.open(encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    # The final 2026-10-19 row is a partial October period, not a full monthly
    # observation. Retain it in the raw file for lineage but exclude it from
    # estimates so a short period is not annualized as a normal month.
    rows = [row for row in rows if row["Date"] != "2026-10-19"]
    values = {name: [float(row[name]) for row in rows] for name in ETF_NAMES}
    monthly = {name: [p / q - 1 for p, q in zip(series[1:], series[:-1])] for name, series in values.items()}
    means = {name: sum(r) / len(r) for name, r in monthly.items()}
    sleeves = {name: {"return": means[name] * 12, "volatility": sqrt(sum((x-means[name])**2 for x in monthly[name])/(len(monthly[name])-1))*sqrt(12)} for name in ETF_NAMES}
    corr = {a: {} for a in ETF_NAMES}
    for a in ETF_NAMES:
        for b in ETF_NAMES:
            numerator = sum((x-means[a])*(y-means[b]) for x,y in zip(monthly[a],monthly[b]))
            denominator = sqrt(sum((x-means[a])**2 for x in monthly[a]) * sum((y-means[b])**2 for y in monthly[b]))
            corr[a][b] = numerator / denominator if denominator else (1.0 if a == b else 0.0)
    return sleeves, corr

def corporate_assessment(wacc=None, terminal_growth=None):
    rows = build(BASE_CASE)
    wacc = BASE_CASE.wacc if wacc is None else wacc
    terminal_growth = BASE_CASE.terminal_growth if terminal_growth is None else terminal_growth
    value = valuation(rows, wacc, terminal_growth)["per_share"]
    market = market_record()["adjusted_close"]
    return {"intrinsic_value": value, "market_price": market, "upside": value / market - 1, "wacc": wacc, "terminal_growth": terminal_growth}

def valuation_scenario_distribution(wacc=None, terminal_growth=None, scenarios=10_000):
    """Run a reproducible, bounded DCF sensitivity distribution.

    The scenario share above/below price is model-assumption sensitivity, not a
    probability forecast for future stock returns. WACC, terminal growth, and a
    modest FCFF scale factor are sampled within disclosed bounds.
    """
    if scenarios < 1_000:
        raise ValueError("At least 1,000 valuation scenarios are required.")
    wacc = BASE_CASE.wacc if wacc is None else wacc
    terminal_growth = BASE_CASE.terminal_growth if terminal_growth is None else terminal_growth
    if not .065 <= wacc <= .125 or not -.02 <= terminal_growth <= .05:
        raise ValueError("Scenario inputs must remain within the displayed app ranges.")
    base_rows = build(BASE_CASE)
    market = market_record()["adjusted_close"]
    # The seed makes a slider selection reproducible across runs while retaining
    # a visibly changing distribution when a user changes an assumption.
    seed = 20261130 + round(wacc * 10_000) * 37 + round(terminal_growth * 10_000)
    rng = Random(seed)
    values = []
    for _ in range(scenarios):
        sampled_wacc = rng.triangular(.065, .125, wacc)
        sampled_growth = rng.triangular(-.02, .05, terminal_growth)
        # This is an explicit operating-outcome sensitivity, not an additional
        # forecast: 85%-115% of the articulated Project 1 FCFF path.
        fcff_scale = rng.triangular(.85, 1.15, 1.0)
        sampled_rows = [{"fcff": row["fcff"] * fcff_scale} for row in base_rows]
        values.append(valuation(sampled_rows, sampled_wacc, sampled_growth)["per_share"])
    ordered = sorted(values)
    def percentile(p):
        return ordered[round((len(ordered) - 1) * p)]
    over = sum(value < market for value in values) / scenarios
    under = sum(value > market for value in values) / scenarios
    return {
        "values": values,
        "scenario_count": scenarios,
        "market_price": market,
        "overvalued_share": over,
        "undervalued_share": under,
        "at_price_share": 1 - over - under,
        "p10": percentile(.10),
        "median": percentile(.50),
        "p90": percentile(.90),
        "assumptions": {
            "wacc_range": (.065, .125),
            "terminal_growth_range": (-.02, .05),
            "fcff_scale_range": (.85, 1.15),
            "selected_wacc": wacc,
            "selected_terminal_growth": terminal_growth,
        },
    }

def policy_cap(corporate, review, indirect_lly_weight):
    """Translate validated valuation and risk evidence to a bounded direct LLY cap."""
    if indirect_lly_weight < 0 or indirect_lly_weight > ISSUER_LIMIT:
        raise ValueError("Indirect LLY look-through must be between 0% and the 8% issuer limit.")
    if corporate["upside"] < -.10: valuation_cap = 0.0
    elif corporate["upside"] <= .10: valuation_cap = .025
    else: valuation_cap = .05
    # Qualitative risks are already reflected in the cited review's permitted cap.
    # Applying a mechanical second penalty would double-count the same evidence.
    evidence_cap = valuation_cap
    issuer_cap = max(0.0, ISSUER_LIMIT - indirect_lly_weight)
    ai_ok, message = validate_ai(review)
    ai_cap = review["recommended_cap"] if ai_ok and review["my_disposition"] != "rejected" else 0.0
    final = min(evidence_cap, issuer_cap, ai_cap, .05)
    reasons = []
    if final < ai_cap: reasons.append("Corporate valuation/risk or issuer look-through bound reduced the AI recommendation.")
    if not ai_ok: reasons.append(message)
    if final == 0: reasons.append("No direct LLY sleeve is eligible under the current guarded policy.")
    return {"valuation_cap": valuation_cap, "evidence_cap": evidence_cap, "issuer_cap": issuer_cap, "ai_cap": ai_cap, "final_cap": final, "ai_guard": message, "reasons": reasons}

def integrated_sleeves(corporate):
    sleeves, corr = etf_estimates()
    # A transparent scenario convention: one-year return signal is clipped to avoid
    # converting a DCF point estimate into an unlimited forecast.
    lly_return = min(.20, max(-.20, corporate["upside"]))
    sleeves["LLY"] = {"return": lly_return, "volatility": .35}
    correlations = {"BIL": .05, "IEF": .10, "LQD": .20, "VTI": .65, "XLV": .75}
    for name in ETF_NAMES:
        corr[name]["LLY"] = correlations[name]
    corr["LLY"] = {**correlations, "LLY": 1.0}
    return sleeves, corr

def evaluate(weights, sleeves, corr):
    historical_return = sum(weights[n] * sleeves[n]["return"] for n in weights)
    variance = sum(weights[a]*weights[b]*corr[a][b]*sleeves[a]["volatility"]*sleeves[b]["volatility"] for a in weights for b in weights)
    reserve = sum(weights[n] for n in RESERVE)
    governing_return = historical_return - FORWARD_RETURN_HAIRCUT - ANNUAL_COST_DRAG
    return {"weights": weights, "return": governing_return, "historical_return": historical_return,
            "forward_haircut": FORWARD_RETURN_HAIRCUT, "annual_cost_drag": ANNUAL_COST_DRAG,
            "volatility": sqrt(max(variance, 0)), "reserve": reserve}

def optimize(corporate, cap, objective=.065, reserve_min=.03):
    sleeves, corr = integrated_sleeves(corporate)
    best = None
    # ETFs retain Project 2's 5% grid; LLY uses the explicit 0/2.5/5% policy grid.
    for lly in (0.0, .025, .05):
        if lly > cap + 1e-12: continue
        units = round((1-lly)/.05)
        for prefix in product(range(units+1), repeat=4):
            final = units-sum(prefix)
            if final < 0: continue
            weights = dict(zip(ETF_NAMES, [x*.05 for x in (*prefix, final)])); weights["LLY"] = lly
            result = evaluate(weights, sleeves, corr)
            if result["return"] >= objective and result["reserve"] >= reserve_min:
                if best is None or result["volatility"] < best["volatility"]: best = result
    return best

def decision(wacc=None, terminal_growth=None, indirect_lly_weight=.0, objective=.065, reserve_min=.03):
    if not 0 < objective < 0.20:
        raise ValueError("Return objective must be between 0% and 20%.")
    if not 0 <= reserve_min <= 1:
        raise ValueError("Reserve minimum must be between 0% and 100%.")
    corporate = corporate_assessment(wacc, terminal_growth)
    review = ai_review(); cap = policy_cap(corporate, review, indirect_lly_weight)
    allocation = optimize(corporate, cap["final_cap"], objective, reserve_min)
    liquid_weight = sum(allocation["weights"].get(sleeve, 0.0) for sleeve in FIVE_DAY_LIQUID_SLEEVES) if allocation else 0.0
    contradiction = review["recommended_cap"] > cap["final_cap"]
    return {"corporate": corporate, "ai": review, "cap": cap, "allocation": allocation, "contradiction": contradiction,
            "mandate": {"return_objective": objective, "reserve_min": reserve_min, "issuer_limit": ISSUER_LIMIT, "direct_lly_policy": (0.0, .025, .05), "horizon_years": 7, "rebalance_frequency": "annual", "turnover_limit": .25, "liquid_weight": liquid_weight, "five_day_liquidity": liquid_weight >= FIVE_DAY_LIQUIDITY_MINIMUM},
            "committee_action": "DEFER direct LLY sleeve; approve ETF-only paper pilot" if cap["final_cap"] == 0 else "REVISE and paper-test the bounded LLY sleeve",
            "system_status": "REVISE: AI and look-through evidence require a refreshed, cited review before live use"}
