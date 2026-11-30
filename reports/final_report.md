# Shipping Throughput Analysis: Monthly Loaded Containers (Imports vs Exports)
Author: Tulay Torun  
Date: 2026 01 02  
Repository: https://github.com/TorunT/shipping_throughput_project

## 1. Executive summary
This project analyzes monthly loaded container throughput measured in TEUs and compares imports and exports over time. The analysis combines statistics and linear algebra to quantify differences and identify recurring seasonal structure.

Key results from the current run:
* Bootstrap 95 percent confidence interval for the mean monthly gap (Imports minus Exports): 88,619 to 95,795 TEUs
* Singular Value Decomposition (SVD) on the imports Year by Month matrix shows that the first component explains 0.963 of the variance, indicating one dominant seasonal pattern in imports

Outputs include a cleaned dataset, saved figures, and printed statistical summaries, making the work reproducible and suitable for a GitHub portfolio.

## 2. Problem statement
Ports and shipping operations are strongly affected by seasonal cycles. Understanding how container volumes change across months supports planning for labor, yard capacity, equipment utilization, and downstream logistics.

This project answers:
* How do imports and exports compare over time?
* What seasonal patterns appear in monthly throughput?
* Can linear algebra summarize the dominant seasonal structure compactly?

## 3. Dataset
Source: New York State Open Data  
Dataset: Loaded Containers Monthly Imports and Exports Through Port Authority of NY NJ Maritime Terminals  
Download link (CSV):
https://data.ny.gov/api/views/629s-5a55/rows.csv?accessType=DOWNLOAD

Each record represents one month and includes:
* Year
* Month
* Type (Imports or Exports)
* Loaded containers volume (TEUs)

TEU means Twenty Foot Equivalent Unit, a standard unit for containerized cargo volume.

## 4. Methods
### 4.1 Data preparation
Steps applied:
* Downloaded the dataset and saved it to `data/raw/containers_teus.csv`
* Standardized column names
* Mapped month names to month numbers
* Built a monthly date index using the first day of each month
* Renamed the dataset specific volume column to a standard `volume` field
* Saved cleaned data as Parquet to support fast reads

### 4.2 Statistical analysis
Imports and exports were pivoted into a monthly time series table with two columns.

Statistics included:
* A time series plot comparing imports and exports over time
* A bootstrap confidence interval for the mean of the monthly difference:
  Imports minus Exports
  Bootstrap was chosen to quantify uncertainty without relying on strict distribution assumptions.

Seasonality included:
* Seasonal decomposition with a 12 month period for imports and exports
* Seasonal plots to visualize repeating monthly structure

### 4.3 Linear algebra analysis (SVD)
To summarize seasonality compactly, imports were reshaped into a matrix:
* Rows: year
* Columns: month (1 to 12)
Each month column was centered by subtracting its mean.

Singular Value Decomposition was applied:
X = U S V transpose

Interpretation:
* V describes dominant month patterns
* S describes how much each pattern contributes
* Variance explained is computed from S squared divided by the total S squared sum

## 5. Results
### 5.1 Imports vs exports over time
The figure below shows imports and exports throughput over time:

![Imports vs Exports](figures/imports_vs_exports.png)

### 5.2 Mean monthly gap between imports and exports
Bootstrap 95 percent confidence interval for mean(Imports minus Exports):
88,619 to 95,795 TEUs

Interpretation:
The interval is strictly positive, indicating that imports exceed exports on average by a large margin in this dataset and time window.

### 5.3 Seasonality patterns
Seasonal component for exports:

![Seasonal Exports](figures/seasonal_exports.png)

Seasonal component for imports:

![Seasonal Imports](figures/seasonal_imports.png)

Interpretation:
Both series show recurring month level structure, which is consistent with seasonal demand and operational cycles.

### 5.4 Dominant seasonal structure from SVD
Top 3 variance explained by SVD components for imports:
0.963, 0.012, 0.010

Interpretation:
A single dominant component captures most of the variation in the imports Year by Month matrix. This summarizes variation in the centered matrix; it does not by itself establish stable seasonality across years.

First SVD monthly pattern for imports:

![SVD First Pattern Imports](figures/svd_first_pattern_imports.png)

## 6. Discussion
Statistics and linear algebra provide complementary insights:
* Bootstrap confidence intervals quantify uncertainty around the average imports minus exports gap.
* Seasonal decomposition shows recurring patterns visually.
* SVD provides a compact mathematical summary of the dominant month structure and quantifies how much of the variation it explains.

From a shipping operations perspective, the results support the idea that planning should account for predictable seasonal variation and persistent import export imbalance in throughput.

## 7. Limitations
* The ordinary bootstrap assumes independent observations; serial dependence may affect interval coverage.
* This dataset covers a specific port authority scope and may not generalize to other ports.
* Public datasets may contain revisions or reporting changes over time.
* The analysis is descriptive and does not attempt to model causal drivers such as macroeconomics, labor events, policy changes, or extreme weather.

## 8. Next steps
* Add forecasting, for example SARIMA or exponential smoothing, to predict future monthly throughput.
* Extend SVD to exports and compare dominant patterns across imports and exports.
* Enrich the analysis with external drivers such as economic indicators, fuel prices, or freight indices.
* Add a simple dashboard or notebook for interactive exploration.

## 9. Reproducibility
From the project root:

Install dependencies:
`pip install -r requirements.txt`

Run the full pipeline:
`python -m src.main`

Outputs:
* Cleaned data: `data/processed/containers_teus_clean.parquet`
* Figures: `reports/figures/`
  * `imports_vs_exports.png`
  * `seasonal_exports.png`
  * `seasonal_imports.png`
  * `svd_first_pattern_imports.png`
