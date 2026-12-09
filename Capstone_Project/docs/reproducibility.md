# Reproducibility Record

Run from the project root:

```powershell
python -m pip install -r requirements.txt
python -m unittest -v test_capstone.py
python run_analysis.py
streamlit run app.py
```

Expected base output: 0% direct LLY cap, ETF-only allocation of BIL 50% / VTI 45% / XLV 5%, 6.65% governing net estimated return, 7.90% historical arithmetic return, 7.68% estimated volatility, and 50% reserve. The governing return includes a 1.00-percentage-point forward haircut and 0.25% annual cost drag. `run_analysis.py` writes the actual UTC run time and Python version into `output/model-output.md`. Any different result requires review of the DCF inputs, AI review file, and ETF data boundary.

Safe failure behavior: invalid AI review dates/citations/caps lose portfolio authority; invalid indirect LLY exposure raises an error; no feasible allocation is returned rather than forced.
