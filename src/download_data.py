import requests
from src.config import RAW_DIR, RAW_CSV_PATH, DATA_URL_CSV

def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Downloading data to: {RAW_CSV_PATH}")
    r = requests.get(DATA_URL_CSV, timeout=60)
    r.raise_for_status()

    RAW_CSV_PATH.write_bytes(r.content)
    print("Download complete.")

if __name__ == "__main__":
    main()
