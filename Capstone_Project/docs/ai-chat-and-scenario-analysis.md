# AI Research Chat and 10,000-Scenario Valuation Design

Educational analysis only; not investment advice. This feature was added in response to faculty feedback that the integrated system should include an in-app AI component able to discuss whether LLY belongs in the portfolio and a deeper scenario-based valuation view.

## Bounded research chat

The **Research assistant** accepts questions about LLY operating performance and guidance, Mounjaro, Zepbound, retatrutide and pipeline status, competitor context, reimbursement/pricing and gray-market risks, valuation, WACC, terminal growth, the DCF scenario distribution, portfolio weights, reserve, liquidity, turnover, XLV look-through, mandate compliance, data lineage, testing, and reversal triggers.

The app's credential-free research assistant uses the current calculated result, saved research context, and submitted question. It prohibits invented market data, citations, forecasts, unrestricted weights, and trade advice. It distinguishes calculated output, dated evidence, live research snapshots, and research gaps. The assistant cannot change a model input, portfolio allocation, policy cap, or committee action.

The project does not request, collect, store, or transmit API keys or other credentials. This preserves a working in-app research experience without requiring an account or exposing a secret.

### On-demand Yahoo Finance snapshot and comparable discipline

The Research Assistant tab includes an optional **Refresh Yahoo Finance snapshot** control for LLY, NVO, and AMGN. It makes a read-only HTTPS request only when I press the button; it collects no credential and saves nothing to the project. The display records the UTC retrieval time, Yahoo request endpoint, ticker, exchange, currency, available price, and any available trailing/forward P/E and market-cap fields. Provider errors, rate limits, or omitted fields are shown openly.

When Yahoo provides trailing P/E for LLY and at least one saved research lead, the app calculates: `LLY trailing P/E / median available NVO and AMGN trailing P/E - 1`. It labels this a live **screen**, not a formal peer valuation. If the required fields are absent, the calculation remains unavailable; the app never fills a missing multiple with an estimate. The live snapshot has no effect on the saved DCF, policy grid, portfolio weights, or committee action.

The saved research context identifies **Novo Nordisk (NVO)** and **Amgen (AMGN)** as competitive research leads in the obesity/incretin area. The list is not complete and is not a formal peer group. The app directs a reviewer to date-aligned public filings and product evidence before drawing a competitor conclusion.

The app deliberately refuses to compare raw share prices across issuers. A share price reflects share count and capital structure, not relative cheapness. The current saved evidence does not contain synchronized peer market capitalization, enterprise value, debt, revenue, EBIT, EPS, or free cash flow. A future formal comparable analysis must build a same-date EV/sales, EV/EBIT, P/E, and free-cash-flow-yield table from verified public data. This limitation is shown rather than hidden or filled with fabricated values.

## 10,000-scenario valuation distribution

The **10,000-scenario valuation** tab runs a seeded Monte Carlo sensitivity analysis of the articulated Project 1 FCFF path. Each scenario draws:

- WACC from a triangular 6.5%-12.5% distribution centered on the selected WACC;
- terminal growth from a triangular -2.0%-5.0% distribution centered on the selected terminal-growth assumption; and
- an FCFF scale factor from 85%-115%, centered on the articulated base FCFF path.

The histogram displays each simulated DCF intrinsic value per share, with a red line at the saved 2026-12-08 LLY adjusted close of $1,424.10, the latest completed close before the 2026-12-09 information cutoff. It shows the 10th percentile, median, 90th percentile, and the percentage of scenarios that produce intrinsic value below or above the saved price.

Those percentages are **model-sensitivity shares**, not probabilities that LLY stock will decline or rise. A histogram is used instead of forcing a normal bell curve because terminal-value mathematics can create a skewed DCF distribution. The simulation informs the explanation for the current DEFER result, but it cannot override the valuation-to-policy bridge or authorize a portfolio weight.

## Decision connection

The chat and scenario tools add useful context to the existing decision rather than replacing it. LLY may remain a compelling research candidate because of GLP innovation, but product concentration, competitive pressure, pricing/reimbursement risk, and valuation expectations remain material. A bounded research ceiling of 2.5% does not override the current 0% valuation cap. The committee therefore retains the ETF-only paper-pilot action unless refreshed cited evidence changes the binding controls.

## Verification

`test_capstone.py` verifies that the distribution contains at least 1,000 scenarios, the over/under/at-price shares reconcile to 100%, percentile ordering is sensible, the credential-free assistant refuses a raw peer-price claim without a live snapshot, and the peer-P/E calculation uses only supplied Yahoo fields rather than fabricating missing data.
