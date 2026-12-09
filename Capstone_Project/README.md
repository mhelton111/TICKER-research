# Meridian LLY Integrated Decision System

I used OpenAI Codex for implementation and a bounded AI-review protocol; I own the analysis and decision. Educational analysis only; not investment advice.

## Committee question

Should Meridian authorize a 0%, 2.5%, or 5% direct LLY satellite sleeve inside its reserve portfolio, and should the committee approve, revise, defer, or reject this system for decision use? The current recommendation is **defer a direct LLY sleeve and approve an ETF-only paper pilot**.

## Run

```powershell
python -m pip install -r requirements.txt
python -m unittest -v test_capstone.py
python run_analysis.py
streamlit run app.py
```

## What is reused and repaired

- `corporate_model.py` is Project 1's articulated LLY DCF, reused with its explicit FY2025 bridge and WACC/terminal-growth limitations.
- `data/etf_prices_through_2026-10-19.csv` and the long-only reserve process reuse Project 2's ETF evidence.
- The capstone repairs the prior separation: LLY valuation now imposes a binding portfolio cap rather than appearing as context only.

## My ownership and project evolution

`docs/development-checkpoints.md` records the A-to-D evolution from reused models, through analyst-caught usability and mandate repairs, to a locked personal prediction that the system contradicted. `docs/analyst-judgment.md` separates my investment judgment from dated public evidence and automated policy controls.

## Non-negotiable guards

- Direct LLY can only be 0%, 2.5%, or 5%; no unrestricted direct-weight input is permitted.
- Direct LLY plus validated XLV look-through cannot exceed the 8% issuer limit.
- The AI review must be dated, cited, on the permitted grid, and accepted or corrected by me. Its output is an upper bound, not a trading instruction.
- The system chooses the lower of AI, valuation/risk, issuer, and 5% policy caps.

## Added research-chat and scenario tools

- **Research assistant:** answers source-bounded questions about competitor research leads, comparable-valuation limits, risk controls, and the LLY decision. It is credential-free, uses only saved evidence and calculated results, and cannot change a model output or portfolio action.
- **10,000-scenario valuation:** shows a seeded DCF sensitivity distribution and the share of bounded scenarios above/below the saved market price. Those shares are model sensitivity, not stock-return probabilities.

See `docs/ai-chat-and-scenario-analysis.md` for assumptions, sources, and limitations.

## Mandate-to-approval workflow

The app exposes a bounded return objective and reserve minimum, then checks the resulting allocation against return, reserve, full-investment, long-only, direct-LLY, total-issuer-exposure, and cited-review conditions. A portfolio that fails any condition is displayed as failed rather than forced into an approval. The workflow adapts the portfolio-mandate and approval-check idea demonstrated in the course video while retaining this project's stricter valuation and research controls.

See `docs/` for sources, memo, validation, and the manual AI protocol. The exact prompt and required evidence retention procedure are in `docs/ai-manual-protocol.md`.

The credential-free research assistant and committee explanation are documented in `docs/ai-chat-and-scenario-analysis.md`. The project does not request, collect, store, or transmit API keys or other credentials.
