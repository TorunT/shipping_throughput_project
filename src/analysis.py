import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

from src.config import PROCESSED_PARQUET_PATH, FIGURES_DIR

def bootstrap_ci_mean(x: np.ndarray, n_boot: int = 5000, alpha: float = 0.05) -> tuple[float, float]:
    rng = np.random.default_rng(42)
    means = np.empty(n_boot, dtype=float)
    n = len(x)
    for i in range(n_boot):
        means[i] = rng.choice(x, size=n, replace=True).mean()
    lo = float(np.quantile(means, alpha / 2))
    hi = float(np.quantile(means, 1 - alpha / 2))
    return lo, hi

def year_month_matrix(series: pd.Series) -> pd.DataFrame:
    s = series.dropna().copy()
    s.index = pd.to_datetime(s.index)
    mat = (
        s.to_frame("y")
        .assign(year=s.index.year, month=s.index.month)
        .pivot(index="year", columns="month", values="y")
        .sort_index()
    )
    return mat

def run_svd(mat: pd.DataFrame) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    X = mat.values.astype(float)
    X_centered = X - X.mean(axis=0, keepdims=True)
    U, S, Vt = np.linalg.svd(X_centered, full_matrices=False)
    var = (S ** 2) / (S ** 2).sum()
    return S, Vt, var

def main() -> None:
    if not PROCESSED_PARQUET_PATH.exists():
        raise FileNotFoundError(
            f"Processed file not found: {PROCESSED_PARQUET_PATH}. Run: python -m src.preprocess"
        )

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(PROCESSED_PARQUET_PATH)

    ts = (
        df.pivot_table(index="date", columns="type", values="volume", aggfunc="sum")
        .sort_index()
        .asfreq("MS")
    )

    # Normalize column names to Title case like Imports, Exports
    ts.columns = [str(c).strip().title() for c in ts.columns]

    # Plot time series
    plt.figure()
    ts.plot()
    plt.title("Loaded containers (TEUs): Imports vs Exports")
    plt.xlabel("Date")
    plt.ylabel("TEUs")
    out = FIGURES_DIR / "imports_vs_exports.png"
    plt.savefig(out, bbox_inches="tight")
    plt.close()
    print(f"Saved figure: {out}")

    # Statistics: bootstrap CI for mean difference
    if "Imports" in ts.columns and "Exports" in ts.columns:
        diff = (ts["Imports"] - ts["Exports"]).dropna().to_numpy()
        lo, hi = bootstrap_ci_mean(diff)
        print(f"Bootstrap 95% CI for mean(Imports - Exports): [{lo:,.0f}, {hi:,.0f}] TEUs")
    else:
        print(f"Could not compute Imports minus Exports. Available columns: {list(ts.columns)}")

    # Seasonal decomposition
    for col in ts.columns:
        s = ts[col].dropna()
        if len(s) < 24:
            print(f"Skipping seasonal decomposition for {col}: not enough data.")
            continue

        decomp = seasonal_decompose(s, model="additive", period=12)
        plt.figure()
        decomp.seasonal.plot()
        plt.title(f"Seasonal component: {col}")
        plt.xlabel("Date")
        plt.ylabel("TEUs")
        out = FIGURES_DIR / f"seasonal_{col.lower()}.png"
        plt.savefig(out, bbox_inches="tight")
        plt.close()
        print(f"Saved figure: {out}")

    # Linear algebra: SVD on Imports matrix
    if "Imports" in ts.columns:
        mat = year_month_matrix(ts["Imports"])
        S, Vt, var = run_svd(mat)
        print("Top 3 variance explained by SVD components (Imports):", np.round(var[:3], 3))

        plt.figure()
        plt.plot(np.arange(1, 13), Vt[0, :], marker="o")
        plt.title("SVD first seasonal pattern (Imports)")
        plt.xlabel("Month number")
        plt.ylabel("Component weight")
        out = FIGURES_DIR / "svd_first_pattern_imports.png"
        plt.savefig(out, bbox_inches="tight")
        plt.close()
        print(f"Saved figure: {out}")
    else:
        print(f"Skipping SVD: Imports column not found. Available columns: {list(ts.columns)}")

if __name__ == "__main__":
    main()
