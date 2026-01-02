from pathlib import Path

# Project root is the folder above /src
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

RAW_CSV_PATH = RAW_DIR / "containers_teus.csv"
PROCESSED_PARQUET_PATH = PROCESSED_DIR / "containers_teus_clean.parquet"

# Public dataset: Loaded Containers Monthly Imports and Exports (Port Authority NY/NJ)
DATA_URL_CSV = "https://data.ny.gov/api/views/629s-5a55/rows.csv?accessType=DOWNLOAD"
