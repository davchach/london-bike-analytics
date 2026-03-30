from pathlib import Path
import pandas as pd

DATA_PATH = Path("data/sample/sample_trips.csv")

def main():
    df = pd.read_csv(DATA_PATH)

    print("\n=== HEAD ===")
    print(df.head())

    print("\n=== COLUMNS ===")
    print(list(df.columns))

    print("\n=== INFO ===")
    print(df.info())

    print("\n=== NULLS ===")
    print(df.isnull().sum().sort_values(ascending=False))

    print("\n=== SAMPLE ROW COUNT ===")
    print(len(df))

if __name__ == "__main__":
    main()