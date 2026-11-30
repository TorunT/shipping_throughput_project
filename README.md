# Shipping Throughput Analysis

A Python data science portfolio project analyzing monthly loaded container imports and exports at the Port Authority of New York and New Jersey, measured in twenty-foot equivalent units (TEUs).

## Methods

- Public CSV ingestion using requests.
- Data validation, date normalization and Parquet output using pandas.
- Bootstrap confidence interval for the mean monthly import/export difference.
- Additive seasonal decomposition with a 12-month period using statsmodels.
- Singular value decomposition (SVD) of a centered year-by-month imports matrix using NumPy.
- Visualizations with Matplotlib.

## Run locally

```bash
python -m venv .venv
# Activate the virtual environment for your operating system.
pip install -r requirements.txt
pip install pyarrow
python -m src.main
```

The pipeline downloads the public dataset, prepares the data and generates figures in `reports/figures/`. Use a fresh local virtual environment rather than the tracked environment directory.

## Results and report

The [project report](reports/final_report.md) records a previous run with a bootstrap interval of 88,619–95,795 TEUs for the mean monthly imports-minus-exports gap and a first SVD component accounting for 96.3% of the centered matrix variation. These values have not been independently rerun here and may change with data revisions.

![Monthly imports and exports](reports/figures/imports_vs_exports.png)

## Limitations

This is descriptive analysis, not a forecasting or causal model. The ordinary bootstrap assumes independent observations; monthly serial dependence may affect interval coverage. The dominant SVD component summarizes variation across years and months, not necessarily a stable seasonal pattern. Forecasting and time-series-aware uncertainty estimation are future extensions.

## Data source

[New York State Open Data: Loaded Containers Monthly Imports and Exports](https://data.ny.gov/d/629s-5a55).

## Reproducibility details

The bootstrap uses 5,000 resamples with seed 42. Python 3.10 or newer is recommended.
