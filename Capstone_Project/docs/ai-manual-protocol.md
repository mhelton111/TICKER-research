# Bounded LLY Research-Review Protocol

I used OpenAI Codex for implementation and the bounded review protocol; I own the analysis and decision. Educational analysis only; not investment advice.

## Purpose and permitted role

The review component may organize public filing evidence and nominate an **upper cap** of 0%, 2.5%, or 5% for a direct LLY sleeve. It may not select a trade, set an unrestricted weight, override the DCF gate, or replace the issuer-look-through check. The engine uses the lower of the review cap, valuation/risk cap, issuer headroom, and the 5% policy maximum.

## Reproducible manual prompt

I use the following exact prompt with a general-purpose generative-AI tool only after attaching or supplying the two SEC links below. I preserve the tool name, date/time, exact response, and any attachments in `data/ai_pilot_review.json` before an official run.

> Information cutoff: 2026-12-09. Read only these public documents: (1) LLY 10-Q filed 2026-10-29, accession 0000059478-26-000108, (2) LLY 8-K filed 2026-10-29, accession 0000059478-26-000104, and (3) LLY 8-K filed 2026-12-07, accession 0000059478-26-000127. For a reserve portfolio, identify evidence relevant to pricing or reimbursement pressure, obesity-drug competition, product concentration, valuation expectations, and indirect LLY exposure through XLV. Do not call healthcare automatically non-cyclical and do not use past stock appreciation as proof of safety. Return valid JSON only with keys `as_of`, `recommended_cap`, `risk_flags`, `citations`, and `my_disposition`. `recommended_cap` must be exactly 0, 0.025, or 0.05. Each citation needs `filing_date`, `accession`, and `url`. This is a research cap, not investment advice.

## Current saved review and challenge

The saved review recommends a 2.5% upper cap and carries three risk flags: pricing/reimbursement, obesity competition, and valuation expectations. The reviewer disposition is `corrected`: a hypothetical 5% output is not accepted because the review does not resolve valuation expectations or validate XLV look-through. The integrated DCF/risk gate is still more conservative and reduces the current direct cap to 0%.

This document is deliberately a manual-protocol record, not a claim that a live model independently verified every public fact. My final evidence retains the exact generated response alongside the prompt and checks each citation against the SEC page. A missing, post-boundary, uncited, rejected, or off-grid review has zero allocation authority.

## Citation corpus

- 10-Q: https://www.sec.gov/Archives/edgar/data/59478/000005947826000108/lly-20260930.htm
- 8-K: https://www.sec.gov/Archives/edgar/data/59478/000005947826000104/lly-20261029.htm
