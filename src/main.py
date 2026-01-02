from src.download_data import main as download_main
from src.preprocess import main as preprocess_main
from src.analysis import main as analysis_main

def main() -> None:
    download_main()
    preprocess_main()
    analysis_main()

if __name__ == "__main__":
    main()
