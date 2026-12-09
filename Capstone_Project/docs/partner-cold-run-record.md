# Independent Partner Cold-Run Record

Independent classroom peer review of the Streamlit application. Reviewers used the README-driven workflow and did not edit source. Educational analysis only; not investment advice.

## Common base case

| Input | Value |
|---|---:|
| LLY DCF WACC | 8.50% |
| Terminal growth | 3.00% |
| Validated indirect LLY exposure | 0.00% |
| Minimum estimated annual return | 6.50% |
| Minimum BIL/IEF reserve | 3.00% |
| Python version | 3.13.15 |

## Carter - independent reproducibility review

| Field | Observed result |
|---|---|
| Reviewer | Carter |
| Date | 2026-12-03 |
| Project source | Classroom project copy; README-driven application launch |
| Base result | App opened and reproduced 0.00% direct LLY, **DEFER direct LLY sleeve; approve ETF-only paper pilot**, and system status **REVISE**. |
| Interactive check | After lowering WACC and substantially increasing terminal growth, Carter observed the direct LLY policy result move to 2.50%. This confirms the valuation controls respond to slider inputs rather than leaving the base result fixed. |
| Scope limitation | Exact terminal commands, alternative slider values, and full test output were not retained. |

## Allie - independent reproducibility review

| Field | Observed result |
|---|---|
| Reviewer | Allie |
| Date | 2026-12-03 |
| Project source | Classroom project copy; README-driven application launch |
| Base result | App opened and reproduced 0.00% direct LLY, **DEFER direct LLY sleeve; approve ETF-only paper pilot**, and system status **REVISE**. |
| Scope limitation | Exact terminal commands, alternative slider values, and full test output were not retained. |

## Combined conclusion

Two independent reviewers reproduced the visible base decision on the same documented Python version. Carter also reproduced the intended 0.00%-to-2.50% sensitivity behavior by changing valuation inputs. This is independent app-level reproducibility evidence. A full command-by-command cold-run transcript remains an optional enhancement, not a claim made by this record.

## Analyst response

The reviewers found no reported app-opening error or contradiction with the documented base decision. No code repair was required. The result supports the decision to keep the app's default recommendation conservative while retaining a visible, bounded sensitivity path.
