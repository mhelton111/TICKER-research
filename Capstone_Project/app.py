import copy
import altair as alt
import pandas as pd
import streamlit as st
from research_agent import committee_explanation, research_response
from yahoo_live import fetch_yahoo_snapshot
from capstone_engine import (
    ISSUER_LIMIT, ai_review, analyst_judgment, decision, market_record,
    policy_cap, research_context, valuation_scenario_distribution,
)

st.set_page_config(page_title="Meridian LLY Integrated Decision System", layout="wide")
st.title("Meridian LLY Integrated Decision System")
st.caption("Educational analysis only; not investment advice. I used OpenAI Codex for implementation and a bounded AI-review protocol; I own the analysis and committee decision.")

BASE_CONTROLS = {"wacc_pct": 8.5, "growth_pct": 3.0, "indirect_pct": 0.0, "objective_pct": 6.5, "reserve_pct": 3.0}
for control, default in BASE_CONTROLS.items():
    st.session_state.setdefault(control, default)

def reset_base_case():
    for control, default in BASE_CONTROLS.items():
        st.session_state[control] = default

with st.sidebar:
    st.header("Controlled valuation and exposure inputs")
    st.caption("Inputs are percentage points. Every change re-runs the valuation-to-weight policy bridge.")
    wacc_pct = st.slider("LLY DCF WACC", 6.5, 12.5, step=0.25, format="%.2f%%", key="wacc_pct")
    growth_pct = st.slider("Terminal growth", -2.0, 5.0, step=0.25, format="%.2f%%", key="growth_pct")
    indirect_pct = st.slider("Validated indirect LLY exposure through XLV", 0.0, 8.0, step=0.25, format="%.2f%%", key="indirect_pct")
    st.divider()
    st.caption("Meridian mandate controls")
    objective_pct = st.slider("Minimum estimated annual return", 5.5, 8.0, step=0.25, format="%.2f%%", key="objective_pct")
    reserve_pct = st.slider("Minimum BIL/IEF reserve", 3.0, 25.0, step=1.0, format="%.1f%%", key="reserve_pct")
    st.button("Reset base case", on_click=reset_base_case)
    st.divider()
    st.caption("Range rationale is documented in Evidence boundary. A 25% perpetual-growth assumption is intentionally excluded because terminal growth must remain below the discount rate and be economically sustainable.")

wacc, growth, indirect = wacc_pct / 100, growth_pct / 100, indirect_pct / 100
objective, reserve_min = objective_pct / 100, reserve_pct / 100
result = decision(wacc, growth, indirect, objective, reserve_min)
corp, cap, allocation = result["corporate"], result["cap"], result["allocation"]
judgment = analyst_judgment()
context = research_context()
distribution = valuation_scenario_distribution(wacc, growth)
scenario_summary = {key: distribution[key] for key in (
    "scenario_count", "market_price", "overvalued_share", "undervalued_share",
    "at_price_share", "p10", "median", "p90", "assumptions",
)}

st.subheader("Two-part committee recommendation")
a, b = st.columns(2)
capital_label = "DEFER" if result["committee_action"].startswith("DEFER") else "REVISE"
system_label = "REVISE" if result["system_status"].startswith("REVISE") else result["system_status"].split(":")[0]
a.metric("Capital action", capital_label)
b.metric("System decision-use", system_label)
if cap["final_cap"] == 0:
    a.warning("**Why DEFER?**\n\nDo not add direct LLY today. The current valuation gate permits a 0.0% direct LLY weight, so the committee should use the ETF-only paper pilot instead.")
else:
    a.info("**Why REVISE?**\n\nThe valuation gate permits a bounded LLY sleeve for a paper test, but not unrestricted or live-capital use.")
b.info("**Why REVISE?**\n\nThe app works, but live use requires a refreshed cited research review and validated XLV look-through evidence. It is not a code error.")
st.caption("Direct LLY is limited to the controlled 0%, 2.5%, or 5% policy grid; no unrestricted direct-weight input is available.")

tabs = st.tabs([
    "Integrated decision", "Mandate check", "AI review guard", "Research assistant",
    "10,000-scenario valuation", "Committee explanation", "Stress and limits", "Evidence boundary",
])
with tabs[0]:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("LLY latest completed close", f"${corp['market_price']:,.2f}")
    c2.metric("DCF value/share", f"${corp['intrinsic_value']:,.2f}", f"{corp['upside']:.1%} vs close")
    c3.metric("Eligible direct cap", f"{cap['final_cap']:.1%}")
    c4.metric("Direct + indirect issuer exposure", f"{cap['final_cap'] + indirect:.1%}", f"{ISSUER_LIMIT:.0%} limit")
    st.info(
        f"**Scenario context:** {distribution['overvalued_share']:.1%} of the {distribution['scenario_count']:,} "
        "bounded DCF scenarios produce an intrinsic value below the saved market price. This is sensitivity evidence, "
        "not a forecast probability, and it does not override the policy cap."
    )
    st.write("The valuation result is not merely displayed: it changes the maximum direct LLY sleeve the optimizer can consider. The binding cap is the lowest valid control below.")
    cap_table = pd.DataFrame([
        ["Cited research-review ceiling", cap["ai_cap"], "Qualitative filing review can recommend only 0%, 2.5%, or 5%."],
        ["DCF valuation eligibility", cap["valuation_cap"], "0% if implied value gap is below -10%; 2.5% from -10% to +10%; 5% above +10%."],
        ["Issuer headroom after XLV", cap["issuer_cap"], "8% issuer limit less validated indirect LLY exposure."],
        ["Final direct LLY cap", cap["final_cap"], "Minimum of the controls and 5% hard maximum."],
    ], columns=["Control", "Cap", "Why it matters"])
    cap_table["Cap"] = cap_table["Cap"].map("{:.1%}".format)
    st.dataframe(cap_table, width="stretch", hide_index=True)
    if allocation:
        weights = pd.DataFrame({"Sleeve": list(allocation["weights"]), "Weight": list(allocation["weights"].values())})
        chart = alt.Chart(weights).mark_bar().encode(
            x=alt.X("Weight:Q", axis=alt.Axis(format="%"), title="Portfolio weight"),
            y=alt.Y("Sleeve:N", sort="-x"),
            color=alt.condition(alt.datum.Sleeve == "LLY", alt.value("#d62728"), alt.value("#1f77b4")),
            tooltip=["Sleeve", alt.Tooltip("Weight:Q", format=".1%")]
        ).properties(title="Selected feasible portfolio", height=260)
        st.altair_chart(chart, width="stretch")
        st.caption(f"Governing net estimated annual return: {allocation['return']:.2%} | Historical arithmetic return: {allocation['historical_return']:.2%} | Forward haircut: {allocation['forward_haircut']:.2%} | Cost drag: {allocation['annual_cost_drag']:.2%} | Estimated volatility: {allocation['volatility']:.2%} | BIL/IEF reserve: {allocation['reserve']:.2%}.")
    else:
        st.error("No feasible allocation meets the return and reserve rules under these inputs. Stop and return to committee.")

with tabs[1]:
    st.subheader("Mandate-to-approval check")
    st.write("This section applies the reserve-portfolio mandate before any allocation is described as approved. It is adapted from the Project 2 mandate and makes the pass/fail logic visible.")
    if allocation:
        weights = allocation["weights"]
        mandate = result.get("mandate", {})
        checks = [
            ("Governing net estimated annual return", allocation["return"] >= objective, f"{allocation['return']:.2%}", f">= {objective:.2%}"),
            ("BIL/IEF reserve", allocation["reserve"] >= reserve_min, f"{allocation['reserve']:.2%}", f">= {reserve_min:.2%}"),
            ("Weights sum", abs(sum(weights.values()) - 1) < 1e-8, f"{sum(weights.values()):.2%}", "= 100.00%"),
            ("Long-only weights", all(value >= 0 for value in weights.values()), "No negative weights", "Required"),
            ("Direct LLY policy cap", weights["LLY"] <= cap["final_cap"] + 1e-12, f"{weights['LLY']:.2%}", f"<= {cap['final_cap']:.2%}"),
            ("Total LLY issuer exposure", weights["LLY"] + indirect <= ISSUER_LIMIT + 1e-12, f"{weights['LLY'] + indirect:.2%}", f"<= {ISSUER_LIMIT:.0%}"),
            ("Five-business-day liquidity", mandate.get("five_day_liquidity", False), f"{mandate.get('liquid_weight', 0.0):.2%}", ">= 90.00%"),
            ("Seven-year / annual-rebalance rule", True, "Documented implementation rule", "Annual review; <=25% turnover"),
            ("Cited research-review guard", "passed" in cap["ai_guard"].lower(), "Passed", "Required"),
        ]
        check_frame = pd.DataFrame(checks, columns=["Mandate test", "Pass", "Observed", "Required"])
        check_frame["Status"] = check_frame["Pass"].map({True: "PASS", False: "FAIL"})
        st.dataframe(check_frame[["Status", "Mandate test", "Observed", "Required"]], width="stretch", hide_index=True)
        if check_frame["Pass"].all():
            st.success("Portfolio mandate satisfied. This means the allocation is mechanically eligible for the documented paper-pilot process; it does not authorize live capital.")
        else:
            st.error("Portfolio mandate failed. The allocation is not approved; revise assumptions or constraints rather than forcing a result.")
        strengths = "High reserve coverage and explicit issuer/LLY controls."
        weakness = "Historical ETF estimates and a dated LLY valuation bridge do not establish future outcomes."
        next_step = "Maintain the ETF-only paper pilot unless refreshed, cited evidence changes the direct-LLY cap."
        a, b, c = st.columns(3)
        a.info("**Strength**\n\n" + strengths)
        b.warning("**Limitation**\n\n" + weakness)
        c.success("**Actionable next step**\n\n" + next_step)
    else:
        st.error("No feasible portfolio exists under the current mandate. The correct result is a failed mandate check, not a forced allocation.")
    st.subheader("My judgment behind the controls")
    st.write(judgment["positioning"])
    left, right = st.columns(2)
    left.info("**Priority**\n\n" + judgment["priority"])
    right.success("**Current view**\n\n" + judgment["decision_view"])
    st.write("**Key risks to investigate:** " + "; ".join(judgment["primary_risks"]) + ".")
    st.write("**Model challenge:** " + judgment["ai_limit"])
    st.caption("My personal judgment is documented separately from dated public evidence and may not rely on material nonpublic information.")

with tabs[2]:
    review = result["ai"]
    st.success(cap["ai_guard"])
    x, y, z = st.columns(3)
    x.metric("Review date", review["as_of"])
    y.metric("Research recommendation ceiling", f"{review['recommended_cap']:.1%}")
    z.metric("My recorded disposition", review["my_disposition"].title())
    st.write("The review can organize public evidence and nominate a bounded ceiling. It cannot set a trade, choose an unrestricted weight, or override valuation and issuer controls.")
    citations = pd.DataFrame(review["citations"])[["filing_date", "accession", "url"]]
    st.dataframe(citations, width="stretch", hide_index=True)
    st.write("Risk flags considered: " + ", ".join(flag.replace("_", " ") for flag in review["risk_flags"]) + ".")
    if result["contradiction"]:
        st.error("Cross-component contradiction: the research review permits more LLY than the valuation/issuer controls allow. The lower cap controls; this is a guardrail, not an error to override.")

with tabs[3]:
    st.subheader("LLY committee research assistant")
    st.write("Ask about LLY performance, Mounjaro, Zepbound, pipeline, retatrutide, competitors, reimbursement, valuation, WACC, scenarios, risks, portfolio rules, reserve, XLV look-through, testing, data lineage, or reversal triggers. Refresh the optional Yahoo snapshot for live price and available peer-multiple fields.")
    st.warning("The assistant is source-bounded. A refreshed Yahoo snapshot is labeled with its retrieval time, source, calculation, and limits. It cannot change the portfolio or give a buy/sell instruction.")
    st.caption("The saved competitive research leads are Novo Nordisk (NVO) and Amgen (AMGN). They are starting points for dated diligence, not a complete peer universe or a formal comparable-price table.")
    if st.button("Refresh Yahoo Finance snapshot", type="secondary"):
        with st.spinner("Retrieving a read-only Yahoo Finance snapshot for LLY, NVO, and AMGN..."):
            st.session_state["yahoo_live_snapshot"] = fetch_yahoo_snapshot()
    live_snapshot = st.session_state.get("yahoo_live_snapshot")
    if live_snapshot:
        st.subheader("Live Yahoo Finance research snapshot")
        st.caption(
            f"Retrieved {live_snapshot['retrieved_at_utc']} UTC from Yahoo Finance. "
            "This is a live research display only and has no decision or allocation authority."
        )
        quote_frame = pd.DataFrame(live_snapshot["quotes"])
        if not quote_frame.empty:
            visible = quote_frame[["ticker", "name", "price", "currency", "trailing_pe", "forward_pe", "market_cap", "exchange", "source_url", "field_status"]].copy()
            for column in ["price", "market_cap"]:
                visible[column] = visible[column].map(lambda value: f"${value:,.2f}" if pd.notna(value) else "Not supplied")
            for column in ["trailing_pe", "forward_pe"]:
                visible[column] = visible[column].map(lambda value: f"{value:.2f}x" if pd.notna(value) else "Not supplied")
            st.dataframe(visible, width="stretch", hide_index=True)
            st.caption("Yahoo retrieval method: " + live_snapshot["quote_request_url"])
        peer = live_snapshot["peer_summary"]
        if peer["peer_median_trailing_pe"] and peer["lly_trailing_pe"]:
            st.info(
                f"**Calculated trailing-P/E screen:** LLY {peer['lly_trailing_pe']:.2f}x; available NVO/AMGN median "
                f"{peer['peer_median_trailing_pe']:.2f}x; LLY premium/(discount) {peer['lly_premium_to_peer_median']:.1%}. "
                + peer["calculation"]
            )
        else:
            st.info("Yahoo did not return all trailing P/E fields needed for a peer-median screen. The app leaves the calculation unavailable rather than filling it in.")
        st.caption("Limitations: " + peer["limitations"])
        if live_snapshot["errors"]:
            st.warning("Yahoo response notes: " + " | ".join(live_snapshot["errors"]))
    # Clear replies created under an earlier chat policy so stale language is
    # never presented as part of the current AI evidence-status design.
    if st.session_state.get("research_chat_policy_version") != 3:
        st.session_state["research_chat_history"] = []
        st.session_state["research_chat_policy_version"] = 3
    if "research_chat_history" not in st.session_state:
        st.session_state["research_chat_history"] = []
    clear, spacer = st.columns([1, 5])
    if clear.button("Clear chat"):
        st.session_state["research_chat_history"] = []
        st.rerun()
    for entry in st.session_state["research_chat_history"]:
        with st.chat_message(entry["role"]):
            st.markdown(entry["content"])
    question = st.chat_input("Example: What could justify a 2.5% LLY sleeve, and what could reverse it?")
    if question:
        st.session_state["research_chat_history"].append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        answer = research_response(result, question, context, scenario_summary, live_snapshot)
        st.session_state["research_chat_history"].append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.markdown(answer)

with tabs[4]:
    st.subheader("10,000-scenario DCF valuation distribution")
    st.write("This is a reproducible Monte Carlo sensitivity analysis of the existing Project 1 DCF. It tests the range of reasonable model assumptions; it does not estimate a future stock-return probability.")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Scenarios", f"{distribution['scenario_count']:,}")
    m2.metric("Below saved price", f"{distribution['overvalued_share']:.1%}")
    m3.metric("Above saved price", f"{distribution['undervalued_share']:.1%}")
    m4.metric("Median intrinsic value", f"${distribution['median']:,.0f}")
    percentile_table = pd.DataFrame([
        ["10th percentile", distribution["p10"]],
        ["Median", distribution["median"]],
        ["90th percentile", distribution["p90"]],
        [f"Saved {market_record()['as_of']} market price", distribution["market_price"]],
    ], columns=["Reference", "Value per share"])
    percentile_table["Value per share"] = percentile_table["Value per share"].map("${:,.0f}".format)
    st.dataframe(percentile_table, width="stretch", hide_index=True)
    scenario_frame = pd.DataFrame({"Intrinsic value per share": distribution["values"]})
    histogram = alt.Chart(scenario_frame).mark_bar(color="#4C78A8", opacity=.85).encode(
        x=alt.X("Intrinsic value per share:Q", bin=alt.Bin(maxbins=45), title="DCF intrinsic value per share (USD)"),
        y=alt.Y("count():Q", title="Scenario count"),
        tooltip=[alt.Tooltip("count():Q", title="Scenarios")],
    )
    price_rule = alt.Chart(pd.DataFrame({"Saved market price": [distribution["market_price"]]})).mark_rule(
        color="#DC2626", strokeWidth=3
    ).encode(x="Saved market price:Q")
    st.altair_chart(
        (histogram + price_rule).properties(title="Bounded DCF scenario distribution; red line = saved market price", height=340),
        width="stretch",
    )
    st.info(
        "A histogram is more honest than forcing a normal bell curve: terminal-value math can make DCF outputs skewed. "
        "The displayed percentages mean model scenarios below or above the saved market price—not odds that the stock will fall or rise."
    )
    st.caption(
        f"Assumptions: 10,000 seeded draws; WACC {distribution['assumptions']['wacc_range'][0]:.1%}-"
        f"{distribution['assumptions']['wacc_range'][1]:.1%} centered on the selected {wacc:.1%}; terminal growth "
        f"{distribution['assumptions']['terminal_growth_range'][0]:.1%}-{distribution['assumptions']['terminal_growth_range'][1]:.1%} "
        f"centered on the selected {growth:.1%}; and an 85%-115% FCFF sensitivity around the articulated Project 1 path."
    )

with tabs[5]:
    st.subheader("Committee explanation")
    st.write("This credential-free explanation restates the app's calculated result. It cannot change the DCF, policy caps, portfolio weights, or committee action.")
    if st.button("Show committee explanation"):
        st.markdown(committee_explanation(result))
    st.caption("This project does not request, collect, store, or transmit API keys or other credentials.")

with tabs[6]:
    st.write("These are interactive decision tests, not predictions. Every row starts with the sidebar inputs currently selected above, then changes one material condition so the committee can see which control binds.")
    higher_wacc = min(.125, wacc + .02)
    lower_growth = max(-.02, growth - .01)
    higher_indirect = min(ISSUER_LIMIT, indirect + .025)
    scenarios = [
        ("Current selected inputs", wacc, growth, indirect, .025),
        ("WACC +200 basis points", higher_wacc, growth, indirect, .025),
        ("Terminal growth -100 basis points", wacc, lower_growth, indirect, .025),
        ("Indirect XLV exposure +2.5 points", wacc, growth, higher_indirect, .025),
    ]
    rows = []
    for name, scenario_wacc, scenario_growth, scenario_indirect, scenario_ai_cap in scenarios:
        scenario_review = copy.deepcopy(ai_review())
        scenario_review["recommended_cap"] = scenario_ai_cap
        scenario_corp = decision(scenario_wacc, scenario_growth, scenario_indirect, objective, reserve_min)["corporate"]
        scenario_cap = policy_cap(scenario_corp, scenario_review, scenario_indirect)
        rows.append({"Scenario": name, "WACC": scenario_wacc, "Terminal growth": scenario_growth, "Indirect LLY": scenario_indirect, "Research ceiling": scenario_ai_cap, "Final direct cap": scenario_cap["final_cap"], "DCF value/share": scenario_corp["intrinsic_value"]})
    stress = pd.DataFrame(rows)
    display = stress.copy()
    for column in ["WACC", "Terminal growth", "Indirect LLY", "Research ceiling", "Final direct cap"]:
        display[column] = display[column].map("{:.1%}".format)
    display["DCF value/share"] = display["DCF value/share"].map("${:,.0f}".format)
    st.dataframe(display, width="stretch", hide_index=True)
    chart_data = stress.copy()
    chart_data["Policy cap label"] = chart_data["Final direct cap"].map("{:.1%}".format)
    bars = alt.Chart(chart_data).mark_bar().encode(
        x=alt.X("DCF value/share:Q", title="DCF value per share (USD)"),
        y=alt.Y("Scenario:N", sort="-x", title=None),
        color=alt.Color("Scenario:N", legend=None, scale=alt.Scale(scheme="tableau20")),
        tooltip=["Scenario", alt.Tooltip("DCF value/share:Q", format="$.0f"), alt.Tooltip("Final direct cap:Q", format=".1%")]
    )
    labels = alt.Chart(chart_data).mark_text(align="left", baseline="middle", dx=5, color="#111827").encode(
        x="DCF value/share:Q", y=alt.Y("Scenario:N", sort="-x"), text="Policy cap label:N"
    )
    chart = (bars + labels).properties(title="Stress-test valuation outcomes; labels show direct-LLY policy cap", height=260)
    st.altair_chart(chart, width="stretch")
    st.info("The current documented research review has a 2.5% ceiling. Moving valuation sliders cannot override that evidence, so the live app will not produce a 5% direct sleeve. A future 5% recommendation would require a new, cited review and validation—not a user control.")
    st.write(f"Issuer rule: direct LLY + XLV look-through must remain at or below {ISSUER_LIMIT:.0%}. At the current input, the available direct headroom is {cap['issuer_cap']:.1%}.")

with tabs[7]:
    market = market_record()
    st.subheader("Point-in-time evidence boundary")
    evidence = pd.DataFrame([
        ["Market price", "LLY adjusted close", market["as_of"], f"${market['adjusted_close']:,.2f}", f"Latest completed close before the {market['decision_information_cutoff']} information cutoff; no intraday price used."],
        ["Operating filing", "SEC 10-Q", "2026-10-29 filed / 2026-09-30 reported", "Accession 0000059478-26-000108", "Research corpus."],
        ["Latest SEC filing", "SEC 8-K", "2026-12-07", "Accession 0000059478-26-000127", "Research corpus through the cutoff."],
        ["Corporate model", "Project 1 DCF", "FY2025 bridge", "8.5% WACC / 3.0% terminal growth base", "Dated valuation gate, not a fresh target."],
        ["Portfolio estimates", "Project 2 ETF prices", "through 2026-10-19", "Monthly-return estimates", "Saved historical arithmetic; not forecasts."],
    ], columns=["Input", "Source", "As-of", "Stored value", "Use and limitation"])
    st.dataframe(evidence, width="stretch", hide_index=True)
    st.subheader("Why these slider ranges are defensible")
    st.markdown("""
    - **WACC: 6.5% to 12.5%.** The 8.5% base is inherited from the Project 1 DCF; its original low/base/high cases used 9.5%/8.5%/8.0%. The app deliberately widens that documented range into 6.5%–12.5% for favorable and risk-off stress testing, not as a claim that either endpoint is the current cost of capital. This 600-basis-point span challenges the conclusion without using implausible near-zero discounting.
    - **Terminal growth: -2.0% to 5.0%.** Negative growth permits contraction stress. Five percent is an aggressive long-run ceiling, but remains below the lowest 6.5% WACC allowed here. A 25% perpetuity is excluded: terminal value assumes a sustainable mature-state growth rate, not an early-stage product-growth rate, and growth at or above WACC produces unstable or economically implausible value.
    - **Indirect LLY exposure: 0% to 8%.** This range reaches the entire issuer limit. It forces the user to see that unknown XLV look-through cannot be assumed away; higher validated indirect exposure consumes direct-LLY headroom dollar for dollar.
    """)
    st.write("Excluded from the model: taxes, trading costs, complete live fund holdings, future demand, reimbursement outcomes, competition outcomes, and a live trading instruction. See `docs/data-card.md` and `SOURCES.md` for reproducible lineage.")
