import pandas as pd
from src.config import RAW_CSV_PATH, PROCESSED_DIR, PROCESSED_PARQUET_PATH

MONTH_TO_NUM = {
    "January": 1, "February": 2, "March": 3, "April": 4,
    "May": 5, "June": 6, "July": 7, "August": 8,
    "September": 9, "October": 10, "November": 11, "December": 12
}

def main() -> None:
    if not RAW_CSV_PATH.exists():
        raise FileNotFoundError(
            f"Raw file not found: {RAW_CSV_PATH}. Run: python -m src.download_data"
        )

    df = pd.read_csv(RAW_CSV_PATH)
    df.columns = [c.strip().lower() for c in df.columns]

    # Fix dataset specific volume column name
    if "loaded containers volume (teus)" in df.columns and "volume" not in df.columns:
        df = df.rename(columns={"loaded containers volume (teus)": "volume"})

    expected = {"year", "month", "type", "volume"}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(f"Missing expected columns: {missing}. Columns found: {list(df.columns)}")

    # Month mapping
    df["month"] = df["month"].astype(str).str.strip()
    df["month_num"] = df["month"].map(MONTH_TO_NUM)
    if df["month_num"].isna().any():
        bad = df.loc[df["month_num"].isna(), "month"].unique()
        raise ValueError(f"Unexpected month values: {bad}")

    # Date and types
    df["year"] = pd.to_numeric(df["year"], errors="raise").astype(int)
    df["date"] = pd.to_datetime(dict(year=df["year"], month=df["month_num"], day=1))
    df["type"] = df["type"].astype(str).str.strip()
    df["volume"] = pd.to_numeric(df["volume"], errors="raise")

    df = df[["date", "year", "month", "month_num", "type", "volume"]].sort_values(
        ["type", "date"]
    ).reset_index(drop=True)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_parquet(PROCESSED_PARQUET_PATH, index=False)
    print(f"Saved cleaned data to: {PROCESSED_PARQUET_PATH}")

if __name__ == "__main__":
    main()
