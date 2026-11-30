# Shipping Throughput Analysis

A Python portfolio project analyzing monthly loaded container imports and exports (TEUs) at Port Authority of NY/NJ maritime terminals using [New York State Open Data](https://data.ny.gov/d/629s-5a55).

## Methods
Data download, cleaning, Parquet storage, monthly time series, bootstrap confidence intervals (5,000 resamples, seed 42), additive seasonal decomposition (12 months), and singular value decomposition of the centered imports year-by-month matrix.

## Reproduce
Use Python 3.10 or newer in a fresh virtual environment.

```bash
python -m pip install -r requirements.txt
python -m src.main
```

See [analysis report](reports/final_report.md) and [figures](reports/figures/). The existing report records a 95% bootstrap interval of 88,619–95,795 TEUs and first SVD component variance share of 0.963; these are historical reported outputs, not newly verified results. Independent resampling may underestimate uncertainty in autocorrelated monthly data. This is descriptive analysis, not a forecasting model.

## Repository hygiene
Use a fresh environment rather than the committed `.venv`. Existing generated files need a separate cleanup review.
