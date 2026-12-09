# Capstone Development Checkpoints

I used OpenAI Codex for implementation; I own the decisions, challenge record, and final recommendation. Educational analysis only; not investment advice.

This record documents how the project evolved from a technically runnable integration into a committee-oriented product. The entries are tied to local Git commits rather than reconstructed dates.

## Checkpoint A — Initial integrated foundation

**Evidence:** `a8d724d` — *Initialize integrated LLY capstone system*

I began by reusing, rather than discarding, prior work: the Project 1 LLY DCF and Project 2 Meridian reserve allocation. The initial decision was to limit direct LLY to 0%, 2.5%, or 5%, and let the corporate valuation pass a cap into the portfolio optimizer. This established the basic integrated product, including a dated market close, saved ETF history, a cited manual research-review protocol, and a two-part committee recommendation.

**What was missing:** a technical integration was not yet enough to make the system decision-ready. The visible controls, mandate evidence, human judgment, and validation trail needed stronger ownership.

## Checkpoint B — Human-led usability and mandate repair

**Evidence:** `b9922b5` — *Expand interactive valuation and stress analysis*; `3e0b210` — *Add mandate to portfolio approval workflow*; `64f530e` and `e7888ab` — analyst-caught interface and stress-test corrections.

I reviewed the app and caught that decimal DCF inputs were displayed misleadingly as 0.0%/0.1% values. I required the interface to show percentage-point controls, economically bounded ranges, and a resettable base case. I also caught that fixed stress scenarios did not visibly respond to the live inputs, so the stress table was changed to start from the selected WACC, terminal growth, and indirect-LLY exposure.

I then added an explicit mandate-to-approval check. The app now checks return, reserve, full investment, long-only construction, direct LLY cap, issuer exposure, and research-review validity before it describes a portfolio as eligible for a paper pilot. This is the move from a model display to a committee product.

## Checkpoint C — Personal judgment challenges the system

**Evidence:** `086c9dc` — personal-judgment and diligence record; `37533ee` — locked pre-run return-mandate prediction; `0122593` — locked return-mandate validation result.

My investment view is that LLY's GLP innovation, including investigational retatrutide, makes it worth researching for potential company-specific growth exposure. I also believe liquidity and a credible return objective must be balanced to protect obligations, investor confidence, and reputation. My primary concerns are product concentration and obesity-drug competition, including lower-cost alternatives.

To challenge my own enthusiasm, I locked a pre-run prediction: increasing the return objective from 6.5% to 7.75% would produce a 5% direct LLY sleeve. The actual result contradicted me. The allocation increased VTI rather than LLY because the $637.42 DCF value versus the then-current $1,394.32 decision-date market close left the valuation cap at 0%. This was a useful result, not a failure: it demonstrated that the system does not let a personal thesis override valuation and mandate controls.

## Checkpoint D — Independent reproducibility review

**Status:** Peer app-validation complete; command-level evidence remains an optional enhancement. Carter and Allie independently followed the README-driven application workflow using Python 3.13.15 on 2026-12-03. At WACC 8.50%, terminal growth 3.00%, indirect LLY exposure 0.00%, return objective 6.50%, and reserve minimum 3.00%, both reproduced 0.00% direct LLY, **DEFER direct LLY sleeve; approve ETF-only paper pilot**, and system status **REVISE**. Carter also observed the direct-LLY policy outcome move to 2.50% after lowering WACC and materially increasing terminal growth.

An independent reviewer will receive a clean project copy and run the documented installation, tests, analysis, and Streamlit commands without editing source. The reviewer will test base settings, changes to WACC/terminal growth/return objective/XLV look-through, mandate checks, and the stress chart. Their Python version, commands, findings, and any confusion will be preserved in the validation record. A successful run is evidence of reproducibility; a failure or usability concern becomes a documented repair rather than being hidden.

## Checkpoint E - Faculty-feedback expansion: AI research and scenario distribution

Faculty feedback requested an in-app AI assistant able to discuss LLY competitors, comparable valuation, risk management, and whether a direct sleeve is justified, as well as a 1,000-plus-scenario valuation view. The implementation adds a source-bounded chat and a reproducible 10,000-scenario DCF distribution. It intentionally refuses to call one share price "cheap" relative to another company without synchronized peer fundamentals and market data. The scenario display uses a histogram rather than forcing a bell curve because DCF outcomes can be skewed by terminal-value math.

This extension strengthens explanation and challenge, not automation. The assistant cannot change the DCF, direct-weight cap, or committee result. The scenario distribution reports model-sensitivity shares above/below the saved price rather than a forecast probability. These boundaries are important because a compelling AI interface should make research gaps visible instead of fabricating certainty.

## What I learned

The value I add is not asking an AI system to pick a stock freely. My role is to define the mandate, choose and challenge the decision constraints, verify public-data lineage, catch misleading interface behavior, decide what counts as enough evidence, and explain why a model result should or should not be adopted. The product is strongest when human judgment and automated controls disagree visibly and can be reconciled.
