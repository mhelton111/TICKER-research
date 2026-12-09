# Bounded LLY Research-Review Record

Educational analysis only; not investment advice. This record preserves the controlled research review that supplies an upper-bound input to the application. It does not authorize a trade or override the valuation and issuer controls.

## Scope and evidence boundary

- **Information cutoff:** 2026-12-09. The market comparison uses the latest completed regular-session close on 2026-12-08; no intraday price is used.
- **Permitted source set:** Lilly 10-Q filed 2026-10-29 (accession `0000059478-26-000108`), Lilly 8-K filed 2026-10-29 (accession `0000059478-26-000104`), and Lilly 8-K filed 2026-12-07 (accession `0000059478-26-000127`).
- **Permitted output:** a direct-LLY research ceiling of exactly 0.0%, 2.5%, or 5.0%, plus risk flags and citations.
- **Prohibited output:** a trade instruction, unrestricted portfolio weight, price target, or use of information after the decision date.

## Exact controlled prompt

> Information cutoff: 2026-12-09. Read only these public documents: (1) LLY 10-Q filed 2026-10-29, accession 0000059478-26-000108, (2) LLY 8-K filed 2026-10-29, accession `0000059478-26-000104`, and (3) LLY 8-K filed 2026-12-07, accession `0000059478-26-000127`. For a reserve portfolio, identify evidence relevant to pricing or reimbursement pressure, obesity-drug competition, product concentration, valuation expectations, and indirect LLY exposure through XLV. Do not call healthcare automatically non-cyclical and do not use past stock appreciation as proof of safety. Return valid JSON only with keys `as_of`, `recommended_cap`, `risk_flags`, `citations`, and `my_disposition`. `recommended_cap` must be exactly 0, 0.025, or 0.05. Each citation needs `filing_date`, `accession`, and `url`. This is a research cap, not investment advice.

## Retained structured review result

```json
{
  "as_of": "2026-12-09",
  "recommended_cap": 0.025,
  "risk_flags": [
    "pricing_and_reimbursement",
    "obesity_competition",
    "valuation_expectations"
  ],
  "citations": [
    {
      "filing_date": "2026-10-29",
      "accession": "0000059478-26-000108",
      "url": "https://www.sec.gov/Archives/edgar/data/59478/000005947826000108/lly-20260930.htm"
    },
    {
      "filing_date": "2026-10-29",
      "accession": "0000059478-26-000104",
      "url": "https://www.sec.gov/Archives/edgar/data/59478/000005947826000104/lly-20261029.htm"
    }
  ],
  "my_disposition": "corrected"
}
```

## Human validation and decision effect

The cited SEC accessions and filing dates fall inside the decision boundary. The recommendation is on the permitted 0%/2.5%/5% grid, and the risk categories match the specified review scope. The 2.5% research ceiling is accepted only as an upper bound. It is not sufficient support for a 5.0% sleeve because it does not resolve valuation expectations or verify indirect LLY exposure through XLV.

The integrated system then applies its other controls. At the base case, the Project 1 DCF value of $637.42 per share is below the $1,424.10 latest completed close before the information cutoff, producing a 0.0% valuation cap. Because the system uses the lowest valid cap, the current direct LLY result is 0.0% and the capital action is **DEFER**. This disagreement between the research ceiling and valuation control is retained as a decision-relevant challenge rather than overridden.

## Integrity note

This is the retained bounded review record used by the application. The credential-free research assistant is separate, has no allocation authority, and cannot alter the documented decision.
