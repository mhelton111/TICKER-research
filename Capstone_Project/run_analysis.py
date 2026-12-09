from datetime import datetime, timezone
from pathlib import Path
import platform
from capstone_engine import decision, market_record

r = decision()
c, cap, a = r["corporate"], r["cap"], r["allocation"]
market = market_record()
lines = ["# Meridian LLY Integrated Decision - Executed Output", "", "Educational analysis only; not investment advice.", "", "## Reproducibility metadata", "", f"- Generated (UTC): {datetime.now(timezone.utc).isoformat(timespec='seconds')}", f"- Python: {platform.python_version()}", f"- Information cutoff: {market['decision_information_cutoff']}; latest completed LLY close: {market['as_of']}; full-month ETF returns through 2026-09-01.", "", "## Decision", "", f"- Committee action: **{r['committee_action']}**", f"- System decision-use status: **{r['system_status']}**", f"- LLY {market['as_of']} close: ${c['market_price']:,.2f}", f"- Base DCF value/share: ${c['intrinsic_value']:,.2f}; implied upside: {c['upside']:.1%}", f"- Guarded direct LLY cap: {cap['final_cap']:.1%}", "", "## Cross-component test", "", f"- AI requested cap: {cap['ai_cap']:.1%}; corporate/issuer guarded cap: {cap['final_cap']:.1%}.", f"- Contradiction detected: {r['contradiction']}."]
if a:
    lines += ["", "## Feasible portfolio", "", "| Sleeve | Weight |", "|---|---:|"] + [f"| {k} | {v:.1%} |" for k,v in a['weights'].items()] + [f"", f"Governing net estimated return: {a['return']:.2%}; historical arithmetic return: {a['historical_return']:.2%}; forward haircut: {a['forward_haircut']:.2%}; cost drag: {a['annual_cost_drag']:.2%}; volatility: {a['volatility']:.2%}; reserve: {a['reserve']:.2%}."]
Path("output").mkdir(exist_ok=True); Path("output/model-output.md").write_text("\n".join(lines), encoding="utf-8"); print("\n".join(lines))
