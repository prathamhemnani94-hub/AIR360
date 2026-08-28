import pandas as pd
from pathlib import Path
from datetime import datetime


RAW_DATA_PATH = Path("../data/raw")
RAW_DATA_PATH.mkdir(parents=True, exist_ok=True)


def collect_from_existing_csv():

    source_file = Path("../data/flights.csv")

    if not source_file.exists():
        print("Source flights.csv not found.")
        return

    data = pd.read_csv(source_file)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    output_file = (
        RAW_DATA_PATH /
        f"flights_{timestamp}.csv"
    )

    data.to_csv(output_file, index=False)

    print("Data collection completed.")
    print(f"Rows collected: {len(data)}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    collect_from_existing_csv()