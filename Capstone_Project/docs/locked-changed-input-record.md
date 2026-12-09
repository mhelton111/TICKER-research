# Locked Changed-Input Record

I used OpenAI Codex for implementation; the prediction below is my judgment. Educational analysis only; not investment advice.

## Pre-run record — locked before execution

| Field | Record |
|---|---|
| Author | Matthew Helton |
| Local timestamp | 2026-12-02T22:55:12-05:00 |
| Decision data boundary | 2026-11-30 after U.S. close |
| Baseline input | Minimum estimated annual return: 6.50% |
| One changed input | Minimum estimated annual return: 7.75% |
| Inputs held constant | 8.50% WACC; 3.00% terminal growth; 0.00% validated indirect LLY exposure; 3.00% reserve minimum; saved 2.50% research-review ceiling. |
| My AI-off prediction | I predict a 5.00% direct LLY sleeve will be selected because stronger return demand should favor LLY's recent stock performance, GLP outlook, including investigational retatrutide, and recent financial performance. I believe 5.00% would make sense for the reserve portfolio under this higher-return mandate. |
| Predicted decision effect | The ETF-only paper pilot will change to a paper-tested portfolio containing 5.00% direct LLY. |
| Rationale and limits | Retatrutide is an investigational molecule, not an approved product, and pipeline potential does not guarantee approval, demand, or value realization. The prediction is a personal investment judgment, not a claim that recent performance makes LLY safe or diversified. |
| Pre-run Git commit | `37533ee293cb5dabadb893ed86fdccfbd1369703` — local commit created before execution. The immutable public URL will be added when this working copy is published. |

## Post-run record — complete only after the locked commit

| Field | Actual result |
|---|---|
| Command and timestamp | `python -B -c "from capstone_engine import decision; r=decision(objective=.0775); ..."` executed 2026-12-02T22:56:31-05:00. |
| Actual direct LLY weight | **0.00%** |
| Actual allocation and mandate status | BIL 50.00%; IEF 0.00%; LQD 0.00%; VTI 45.00%; XLV 5.00%; LLY 0.00%. Estimated return 7.86%, volatility 7.62%, reserve 50.00%. The 7.75% return objective and 3.00% reserve minimum passed; direct LLY remained deferred. |
| Predicted versus actual decision effect | Prediction was incorrect. The higher return objective increased VTI from the base allocation but did not add direct LLY. Capital action remained **DEFER direct LLY sleeve; approve ETF-only paper pilot**. |
| Explanation of difference | The changed return objective affects the optimizer only after the eligibility controls are applied. The base corporate DCF remained $637.42 per share versus a $1,394.32 decision-date close, a -54.3% value gap. That produced a 0.00% valuation cap, which was lower than the 2.50% research-review ceiling; the optimizer could not use LLY to pursue the higher return target. This is the intended cross-component challenge to my initial GLP/performance thesis. |
| Base restored and retested | `python -B run_analysis.py` restored the 6.50% objective base output: BIL 65.00% / VTI 30.00% / XLV 5.00% / LLY 0.00%. `python -B -m unittest -v test_capstone.py` then passed all 11 tests at 2026-12-02T22:56:31-05:00. |

## Public support and evidence boundary

Lilly described retatrutide as investigational and in Phase 3 development as of the decision-period public materials. It should be treated as pipeline potential, not marketed-product revenue. See Lilly's [clinical pipeline](https://www.lilly.com/science/research-development/pipeline) (pipeline information dated October 29, 2026) and [retatrutide information page](https://www.lilly.com/news/stories/what-to-know-about-retatrutide). The current model still controls direct LLY exposure through the dated DCF, the 2.5% research ceiling, issuer headroom, and portfolio mandate.
