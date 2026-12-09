"""Credential-free, source-bounded LLY committee research assistant.

It only explains saved public evidence and calculated model results. It has no
network access, account, credential, or authority to alter a committee action.
"""
from __future__ import annotations


def committee_explanation(result: dict) -> str:
    """Explain the current calculated controls without external services."""
    cap = result["cap"]
    corp = result["corporate"]
    allocation = result.get("allocation")
    reserve = f"{allocation['reserve']:.1%}" if allocation else "not available"
    return (
        "### Decision rationale\n"
        f"**{result['committee_action']}** The current DCF value is ${corp['intrinsic_value']:,.2f} "
        f"per share versus a ${corp['market_price']:,.2f} completed market close. That value gap "
        f"keeps the permitted direct LLY weight at {cap['final_cap']:.1%}. The selected portfolio "
        f"therefore remains an ETF-only paper pilot with a {reserve} BIL/IEF reserve.\n\n"
        "### Binding controls\n"
        f"The research-review ceiling is {cap['ai_cap']:.1%}, but the valuation/risk gate is more "
        f"restrictive at {cap['valuation_cap']:.1%}. The lower control governs. Direct LLY plus "
        "validated XLV look-through must also stay within the 8.0% issuer limit.\n\n"
        "### Risks and reversal triggers\n"
        "Key risks remain pricing or reimbursement pressure, obesity-drug competition, product "
        "concentration, and valuation expectations. Revisit the recommendation only after refreshed "
        "cited evidence, validated XLV look-through, and evidence that changes the binding controls.\n\n"
        "### Evidence status\n"
        "This credential-free assistant restates saved evidence and calculated controls. It cannot "
        "fetch live information or alter the calculated decision."
    )


def research_response(result: dict, question: str, research_context: dict, scenario_summary: dict, live_snapshot: dict | None = None) -> str:
    """Answer anticipated committee questions from saved evidence and model outputs."""
    query = question.lower()
    corporate, cap = result["corporate"], result["cap"]
    allocation = result.get("allocation") or {}
    sections: list[str] = []

    def has(*terms: str) -> bool:
        return any(term in query for term in terms)

    if has("help", "what can", "topics", "menu", "ask"):
        sections.append(
            "### Committee topics available\n"
            "Ask about LLY operating performance, Mounjaro, Zepbound, retatrutide or pipeline, competitors, "
            "pricing or reimbursement, valuation, WACC, terminal growth, the 10,000-scenario distribution, "
            "portfolio weights, reserve, liquidity, turnover, XLV look-through, mandate compliance, evidence, "
            "testing, data lineage, reversal triggers, or the DEFER/REVISE recommendation."
        )
    if has("revenue", "earnings", "guidance", "performance", "mounjaro", "zepbound", "financial"):
        sections.append(
            "### Operating performance and guidance\n"
            "The saved Lilly Q3 2026 release reports $24.4 billion of revenue, up 39% year over year, driven "
            "primarily by Mounjaro and Zepbound. It raised 2026 revenue guidance to $91 billion through $92 billion. "
            "The 10-Q attributes strong demand to those products while noting lower realized prices in the U.S. "
            "This supports operating momentum, but it does not by itself establish a fair share price or portfolio weight."
        )
    if has("pipeline", "retatrutide", "glp", "obesity", "drug", "approval", "clinical", "phase"):
        clinical_sources = [
            f"[{item['name']}]({item['url']})"
            for item in research_context["decision_corpus"]
            if item["name"] in ("LLY 8-K", "Lilly Innovation Day release")
        ]
        sections.append(
            "### Pipeline and product thesis\n"
            "Lilly's December 7 Innovation Day release describes a late-stage incretin pipeline with four Phase 3 "
            "assets and clinical programs across more than 30 indications. Retatrutide remains investigational, so "
            "the system treats it as potential rather than approved-product cash flow. Current Mounjaro/Zepbound "
            "execution and pipeline optionality both matter, but neither removes valuation, access, competition, "
            "or concentration risk.\n\n"
            "**Cited saved clinical/pipeline sources:** " + "; ".join(clinical_sources) + "."
        )
    if has("competitor", "competition", "novo", "amgen", "wegovy", "cagrisema", "peer"):
        leads = "; ".join(f"{item['company']} ({item['ticker']})" for item in research_context["competitor_research_leads"])
        sections.append(
            "### Competition and market structure\n"
            f"The saved competitive research leads are {leads}. Novo's Q3 2026 report describes Wegovy pill launches, "
            "obesity-volume growth, and a pipeline including CagriSema and oral zenagamtide. Amgen remains a saved "
            "obesity-pipeline research lead through its Q3 2026 10-Q. This is competitive context, not a complete "
            "peer ranking or a claim that any one product outcome is certain."
        )
        if live_snapshot:
            peer = live_snapshot["peer_summary"]
            if peer["peer_median_trailing_pe"] and peer["lly_trailing_pe"]:
                sections.append(
                    "**Live Yahoo Finance screen:** LLY trailing P/E is "
                    f"{peer['lly_trailing_pe']:.2f} versus a {peer['peer_median_trailing_pe']:.2f} median for "
                    f"available NVO/AMGN trailing P/E values, a {peer['lly_premium_to_peer_median']:.1%} premium/(discount). "
                    "This is a screen, not a peer-value conclusion; see the live-data limitation shown in the app."
                )
    if has("price", "comparable", "multiple", "valuation", "cheap", "expensive", "ev/", "p/e", "dcf", "wacc", "terminal"):
        sections.append(
            "### Valuation and comparable discipline\n"
            f"The reused DCF produces ${corporate['intrinsic_value']:,.2f} per share against the saved "
            f"${corporate['market_price']:,.2f} completed close, an implied {corporate['upside']:.1%} gap. "
            "The displayed WACC and terminal-growth ranges are sensitivity controls, not forecasts. A share price "
            "cannot be compared directly across companies because share counts and capital structures differ. A formal peer "
            "conclusion requires synchronized price, share count, net debt, revenue, EBIT, EPS, and free-cash-flow data."
        )
        if live_snapshot:
            peer = live_snapshot["peer_summary"]
            if peer["peer_median_trailing_pe"] and peer["lly_trailing_pe"]:
                sections.append(
                    "**Live Yahoo Finance calculation:** " + peer["calculation"] + " "
                    f"Current available values give LLY {peer['lly_trailing_pe']:.2f}x and the peer median "
                    f"{peer['peer_median_trailing_pe']:.2f}x. This does not change the dated DCF or direct-LLY cap."
                )
    if has("scenario", "monte", "simulation", "distribution", "bell", "histogram", "probability"):
        sections.append(
            "### 10,000-scenario valuation distribution\n"
            f"The distribution runs {scenario_summary['scenario_count']:,} seeded DCF sensitivities across WACC, "
            "terminal growth, and an 85%-115% FCFF scale around the articulated Project 1 path. "
            f"{scenario_summary['overvalued_share']:.1%} of draws are below the saved price and "
            f"{scenario_summary['undervalued_share']:.1%} are above it. These are model-sensitivity shares, not odds "
            "that LLY will fall or rise. The chart is a histogram rather than a forced normal bell curve because "
            "terminal-value math can create skew."
        )
    if has("risk", "reimbursement", "pricing", "gray", "grey", "counterfeit", "concentration", "downside", "legal", "regulatory"):
        sections.append(
            "### Risk management\n"
            "The principal saved risks are pricing and reimbursement pressure, obesity-drug competition, product "
            "concentration, valuation expectations, lower-cost alternatives, and gray-market or unregulated-product "
            "concerns. The December research update does not remove those risks. The system manages them through a "
            "constrained direct-weight grid, valuation gate, issuer limit, reserve rule, cited evidence boundary, and "
            "a paper-pilot recommendation rather than a live trade instruction."
        )
    if has("portfolio", "weight", "allocation", "reserve", "liquidity", "turnover", "mandate", "xlv", "issuer", "rebalance"):
        weights = allocation.get("weights", {})
        mix = ", ".join(f"{name} {weight:.1%}" for name, weight in weights.items() if weight > 0) or "no feasible allocation"
        sections.append(
            "### Portfolio and mandate\n"
            f"The current feasible mix is {mix}. It has a {allocation.get('reserve', 0):.1%} BIL/IEF reserve and "
            f"an estimated {allocation.get('return', 0):.2%} historical return. The inherited mandate includes a "
            "seven-year horizon, annual rebalancing, 25% turnover monitoring, at least 90% five-business-day liquidity, "
            "long-only weights, and an 8% issuer limit. Direct LLY plus validated XLV look-through must remain within "
            "that 8% limit; an unverified XLV value is not assumed to be zero."
        )
    if has("defer", "revise", "decision", "recommend", "why", "2.5", "5%", "five percent", "reversal", "reject"):
        sections.append(
            "### Committee action and reversal triggers\n"
            f"The capital action is **{result['committee_action']}** because the final direct-LLY cap is "
            f"{cap['final_cap']:.1%}. The research ceiling is {cap['ai_cap']:.1%}, but the valuation gate is lower "
            f"at {cap['valuation_cap']:.1%}, so the lower control governs. A 2.5% sleeve would require a valuation "
            "result inside or above the policy band, refreshed cited evidence, validated XLV look-through, and a feasible "
            "portfolio. A 5% sleeve requires those conditions plus materially stronger support for the higher policy band. "
            "Credible sustained value deterioration, a material leadership change, legal or regulatory developments, or a "
            "mandate breach support rejection rather than defer."
        )
    if ("ai" in query.split() or has("assistant", "chat", "source", "data", "test", "validation", "locked", "reproduc", "reproduce")):
        sections.append(
            "### Evidence, controls, and validation\n"
            f"This credential-free assistant uses the saved evidence cutoff of {research_context['as_of']} and cannot "
            "fetch live information, alter inputs, or change the decision. The app checks the research record's date, "
            "citations, and 0%/2.5%/5% grid. The project includes 20 automated tests, a Project 1 DCF known-answer "
            "reconciliation, a Week 3 training-case reconciliation, a partial-month exclusion test, a locked changed-input "
            "record, and two classroom peer runs."
        )
    if not sections:
        sections.append(
            "### Current committee summary\n"
            f"The current capital action is **{result['committee_action']}**. The DCF value is "
            f"${corporate['intrinsic_value']:,.2f} versus a saved ${corporate['market_price']:,.2f} completed close, "
            f"so the valuation gate sets a {cap['final_cap']:.1%} direct-LLY cap. Ask a more specific committee question "
            "about operating performance, pipeline, competitors, valuation, scenarios, risks, portfolio rules, data, "
            "tests, or reversal triggers."
        )
    sections.append(
        "### Evidence status\n"
        "The answer uses saved public evidence and calculated model results through the displayed information cutoff. "
        "If I refreshed a live Yahoo Finance snapshot in this session, that snapshot is separately labeled with its "
        "retrieval time, source endpoint, fields, calculation, and limits. The assistant does not invent missing values, "
        "clinical outcomes, forecasts, or a trading instruction."
    )
    return "\n\n".join(sections)
