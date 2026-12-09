# Validation and AI Use

I used OpenAI Codex for implementation and a bounded AI-review protocol; I own the analysis and decision. Educational analysis only; not investment advice.

## Evidence, source, and AI-use record

The current information cutoff is 2026-12-09. `SOURCES.md` and `docs/data-card.md` identify the saved Lilly filings, December 8 completed market close, ETF-history vendor/download date, transformations, exclusions, and the competitor-source boundary. The material implementation interactions occurred from 2026-12-02 through 2026-12-09. The key implementation requests were to integrate the existing LLY DCF with the Meridian optimizer, make the DCF result constrain a 0%/2.5%/5% direct-LLY policy grid, make every slider affect a visible decision output, and add failure tests. I inspected the resulting logic, caught input-scale, stress-chart, reset, partial-month, and forward-return-governance issues, and added explicit tests for each repaired control.

The exact bounded research prompt, retained structured result, cited filing corpus, and disposition are preserved in [`docs/ai-review-record.md`](ai-review-record.md) and [`docs/ai-manual-protocol.md`](ai-manual-protocol.md). The implementation output is checked against source files, known answers, and executable tests rather than accepted because an AI system produced it.

## AI component

The load-bearing component is `ai_pilot_review.json`, read by `ai_review()` and guarded by `validate_ai()` in `capstone_engine.py`. Its allowed job is to convert a dated public filing corpus into a cited risk review and recommend one policy-grid cap: 0%, 2.5%, or 5%. Code cannot reliably read, organize, and contextualize qualitative management disclosures; the AI output is therefore material but never autonomous.

The guard rejects output with a post-boundary date, missing citation, unsupported cap, or missing recorded disposition. The manual protocol records that I corrected an initial 5% AI suggestion to 2.5% because it did not independently resolve valuation expectations or XLV look-through. Current corporate valuation/risk then reduces the final cap to 0%. This is a documented challenge, not AI agreement.

## Validation evidence

`python -m unittest -v test_capstone.py` performs the following checks:

- **Known answers:** the copied Project 1 base DCF reconciles to $637.42 per share before it is permitted to influence the portfolio. The test suite also reconciles the published Week 3 course DCF training case to $27.4974 per share.
- **AI failure tests:** a valid dated/cited/grid-constrained review is accepted; a post-boundary review and an off-grid 10% recommendation are refused.
- **Integration/failure tests:** the current valuation gap caps LLY at 0%; indirect exposure cannot expand the cap; and the AI's 2.5% request is visibly contradicted by the corporate/risk cap.
- **Portfolio and forward-return tests:** the documented base weights reconcile exactly; weights add to 100%; the selected mix meets the 6.5% governing net-return objective and 3% reserve minimum; and its governing return is exactly the historical arithmetic estimate less the 1.00-point forward haircut and 0.25% cost drag.

The test suite is evidence that the controls execute. It is not evidence that a DCF forecast, ETF estimate, or qualitative research judgment will prove correct.

## Independent AI comparison

On 2026-12-09, I used Gemini as a second independent AI system to review the same bounded base-case result shown by the application: 0.00% direct LLY, **DEFER** capital action, and **REVISE** system-decision status. Gemini returned the same bounded result. I treated this as a comparison of the decision explanation, not as an independent execution of my Python code or proof that the valuation is correct. The reproducible evidence remains the saved data, calculation code, and 20 executable tests.

The comparison matters because agreement alone is not a validation method. The result still remains subject to the model's dated inputs, DCF assumptions, issuer-limit convention, and documented evidence boundary. I retained the conservative result because the AI comparison did not identify a source-backed reason to override the valuation or concentration controls.

## Issues I caught and corrected

During app review, I caught that the original Streamlit sliders stored decimal inputs (for example, `0.085`) while using a percent-format display. The interface therefore showed misleading values near 0.0% or 0.1% rather than a decision-ready 8.5% WACC and 3.0% terminal-growth base. The underlying model received decimal values correctly, but the visible control labels could have led a committee member to misread the assumption scale.

The correction was to present all three controls in percentage points and convert them to decimals only when calling the decision engine. The revised controls are WACC 6.5%–12.5%, terminal growth -2.0%–5.0%, and validated indirect LLY exposure 0%–8.0%, each in 25-basis-point increments. The Evidence Boundary tab and `docs/data-card.md` now explain why those ranges are economically bounded. This check matters because an interface can be technically runnable while still communicating an incorrect decision input.

I also caught that the original stress table used fixed scenarios. While mathematically valid, it did not visibly respond to the sidebar assumptions and could make an observer think the stress results were disconnected from the app. The revised stress table now begins with the current selected WACC, terminal growth, and indirect-LLY exposure, then applies one change at a time: +200 basis points to WACC, -100 basis points to terminal growth, and +2.5 percentage points to indirect XLV exposure. The table intentionally retains the saved 2.5% research ceiling. A 5% recommendation would require a new, cited review and validation; it is not made available by changing a valuation slider.

I then caught that the original stress chart could appear blank when every tested scenario correctly produced a 0% direct-LLY cap. Zero-width bars were an accurate numeric result but poor communication. The replacement graph uses colorful DCF value-per-share bars for each live stress scenario and prints the direct-LLY policy cap beside each bar. This preserves the control result while ensuring that a committee can see the magnitude and direction of the valuation stress.

## Locked Changed-Input Record

The completed record is [`docs/locked-changed-input-record.md`](locked-changed-input-record.md). The pre-run prediction was committed in local commit `37533ee` before execution. It changed only the return objective from 6.50% to 7.75%, predicted a 5.00% LLY sleeve, and was contradicted by the actual 0.00% direct-LLY result. The record includes the actual allocation, reconciliation, base restoration, and test result. Its immutable public URL will be available once the repository is published.

## Independent reproducibility evidence

[`docs/partner-cold-run-record.md`](partner-cold-run-record.md) records two independent classroom runs. Carter and Allie each launched the README-driven app on Python 3.13.15 using the documented base case and reproduced 0.00% direct LLY, **DEFER**, and **REVISE**. Carter also observed the intended 0.00%-to-2.50% cap sensitivity after changing valuation assumptions. The record transparently notes that full command transcripts were not retained.

## AI research chat and valuation-distribution checks

The expanded app includes a credential-free, source-bounded research assistant and a 10,000-scenario DCF sensitivity distribution. Tests verify that at least 1,000 scenarios run, their over/under/at-price shares reconcile to 100%, percentile ordering is sensible, and the research assistant refuses to manufacture a raw peer-price comparison. See [`docs/ai-chat-and-scenario-analysis.md`](ai-chat-and-scenario-analysis.md).
