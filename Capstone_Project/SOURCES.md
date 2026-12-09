# Sources

- SEC LLY submissions metadata: https://data.sec.gov/submissions/CIK0000059478.json (accessed 2026-12-09; information cutoff 2026-12-09).
- LLY 10-Q filed 2026-10-29: https://www.sec.gov/Archives/edgar/data/59478/000005947826000108/lly-20260930.htm
- LLY 8-K filed 2026-10-29: https://www.sec.gov/Archives/edgar/data/59478/000005947826000104/lly-20261029.htm
- LLY historical prices, 2026-12-08 completed close: https://finance.yahoo.com/quote/LLY/history/ (accessed 2026-12-09; source record preserved in `data/lly_market_2026-12-08.json`).
- Optional live research snapshot: Yahoo Finance ticker pages for LLY, NVO, and AMGN, retrieved through the `yfinance` adapter only when the in-app refresh button is pressed. The app prints the actual retrieval time, per-ticker Yahoo URL, fields supplied, calculation, and limitations; it does not persist the response or use it in the dated decision record.
- LLY 8-K filed 2026-12-07: https://www.sec.gov/Archives/edgar/data/59478/000005947826000127/lly-20261207.htm
- Lilly Innovation Day release, 2026-12-07: https://investor.lilly.com/news-releases/news-release-details/lilly-showcase-depth-and-breadth-clinical-stage-pipeline
- Project 1 LLY DCF: `corporate_model.py`, copied from `Project_1_Corporate_Finance_Application/lly_model.py`.
- Project 2 ETF history and mandate: `data/etf_prices_through_2026-10-19.csv`, `prior_evidence/Lab_13_Mandate.md`, and `prior_evidence/Lab_14_Baselines.md`.
- Lilly clinical development pipeline: https://www.lilly.com/science/research-development/pipeline (pipeline information current as of October 29, 2026; accessed 2026-12-02).
- Lilly retatrutide information: https://www.lilly.com/news/stories/what-to-know-about-retatrutide (retatrutide remains investigational; accessed 2026-12-02).
- Competitor research leads, not a formal peer-valuation data source: Novo Nordisk Q3 2026 report https://attachment.news.eu.nasdaq.com/abe4f9fe06f62a70f6cbcdc89007c2238 and Amgen Q3 2026 Form 10-Q https://www.sec.gov/Archives/edgar/data/318154/000031815426000155/amgn-20260930.htm. Their financial/market data are intentionally not used without a synchronized, dated peer-data build.
