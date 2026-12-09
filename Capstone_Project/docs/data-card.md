# Data Card and Point in Time Boundary

| Input | Source and as-of | Use / exclusion |
|---|---|---|
| LLY adjusted close | Yahoo Finance historical prices; 2026-12-08 close $1,424.10 | Latest completed regular-session close before the 2026-12-09 information cutoff. Stored in `data/lly_market_2026-12-08.json`; no intraday price is used. |
| LLY operating filing | SEC 10-Q filed 2026-10-29, report date 2026-09-30, accession 0000059478-26-000108 | Public-document corpus for the AI review and corporate-risk evidence. |
| LLY earnings filing | SEC 8-K filed 2026-10-29, accession 0000059478-26-000104 | Supporting public-document corpus. |
| LLY DCF | Project 1 model; FY2025 bridge, 8.5% base WACC, 3.0% terminal growth | Corporate valuation gate, not a current-price forecast. |
| ETF prices | Yahoo Finance adjusted-close download, downloaded 2026-10-20; levels stored through 2026-10-19 | The final 2026-10-19 observation is a partial month and is excluded from monthly-return estimates. Full prior months supply annualized arithmetic return, sample volatility, and correlation estimates. |
| AI review | `data/ai_pilot_review.json`, bounded at 2026-12-09 | Citation-checked upper cap only; no uncited AI output changes allocation. |
| Research-assistant context | `data/research_context.json`, bounded at 2026-12-09 | LLY filing corpus plus current saved competitor research leads. Not a live data feed, complete peer universe, or formal comparable-valuation dataset. |
| DCF scenario distribution | 10,000 seeded draws from the articulated Project 1 FCFF path | Triangular WACC, terminal-growth, and FCFF sensitivity ranges. Share above/below price is model sensitivity, not a future-return probability. |
| XLV LLY look-through | User-entered only when validated from a dated holdings source | Required for live use; an unverified value cannot support adoption. |

No credentials or personal data are stored. Public data are preserved for educational reproducibility; source-provider redistribution rights are not asserted.

## Transformation and lineage

The market close is stored verbatim as a point-in-time comparison input. The copied DCF uses the Project 1 model's explicit forecast bridge and produces a per-share value; this capstone does not silently replace its assumptions with a new forecast. The scenario distribution rescales the same articulated FCFF path by 85%-115% and draws WACC/terminal growth only within the displayed ranges; it is a reproducible sensitivity exercise, not a new forecast. The final 2026-10-19 ETF observation is a partial October period; it remains in the raw saved file for lineage but is excluded before full-month returns are calculated. Full-month ETF adjusted-close levels are converted to sequential monthly returns, arithmetic mean return annualized by multiplying by 12, sample volatility annualized by multiplying by the square root of 12, and pairwise correlations calculated from the same saved monthly observations. The governing return subtracts a 1.00-percentage-point forward haircut and a 0.25% annual cost drag from the historical arithmetic estimate before testing the portfolio objective. The optimizer tests the inherited 5% ETF grid and only the 0%/2.5%/5% direct-LLY grid. It applies the inherited seven-year horizon, annual-rebalance, 25% turnover-monitoring, 90% five-business-day liquidity, long-only, 8% issuer, and reserve rules as documented controls. It excludes taxes beyond the stated cost drag, bid-ask costs, live holdings look-through, and post-boundary information.

## Controlled-app input ranges

The app exposes WACC from 6.5% to 12.5% in 25-basis-point increments around the inherited 8.5% base. The Project 1 low/base/high cases used 9.5%/8.5%/8.0%; the wider app span is explicitly a favorable-to-risk-off sensitivity range, not a new estimate of WACC. Terminal growth runs from -2.0% to 5.0%, also in 25-basis-point increments. The negative endpoint tests contraction, while the 5.0% endpoint is deliberately aggressive but remains below the 6.5% minimum WACC. A 25% perpetual-growth control is excluded because terminal value represents sustainable mature-state growth and growth at or above WACC makes the Gordon-growth result economically unstable. Validated indirect LLY exposure through XLV runs from 0% to the 8% issuer limit, so it visibly consumes direct-LLY headroom dollar for dollar.
