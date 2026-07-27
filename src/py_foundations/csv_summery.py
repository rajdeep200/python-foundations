import csv
from pathlib import Path

def read_sales(csv_path: Path) -> None:
    with csv_path.open(
        mode="r",
        encoding="utf-8",
        newline=""
    ) as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            print(row)



def main() -> None:
    csv_path = Path("data/sales.csv")
    read_sales(csv_path)


if __name__ == "__main__":
    main()