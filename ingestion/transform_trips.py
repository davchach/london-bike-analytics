from pathlib import Path
import sys
import pandas as pd

RAW_PATH = Path("data/sample/sample_trips.csv")
OUTPUT_DIR = Path("data/silver")
OUTPUT_PATH = OUTPUT_DIR / "trips.parquet"


def transform_trips(df: pd.DataFrame) -> pd.DataFrame:
    rename_map = {
        "Number": "trip_id",
        "Start date": "start_timestamp",
        "Start station number": "start_station_id",
        "End date": "end_timestamp",
        "End station": "end_station_name",
        "End station number": "end_station_id",
        "Start station": "start_station_name",
        "Bike number": "bike_id",
        "Bike model": "bike_model",
        "Total duration": "trip_duration_text",
        "Total duration (ms)": "trip_duration_ms",
    }

    missing_raw_cols = [col for col in rename_map.keys() if col not in df.columns]
    if missing_raw_cols:
        raise ValueError(
            "Missing required raw columns: "
            + ", ".join(missing_raw_cols)
            + f". Present columns: {list(df.columns)}"
        )

    df = df.rename(columns=rename_map).copy()

    df["start_timestamp"] = pd.to_datetime(df["start_timestamp"], errors="coerce")
    df["end_timestamp"] = pd.to_datetime(df["end_timestamp"], errors="coerce")

    df["trip_id"] = pd.to_numeric(df["trip_id"], errors="coerce").astype("Int64")
    df["start_station_id"] = pd.to_numeric(df["start_station_id"], errors="coerce").astype("Int64")
    df["end_station_id"] = pd.to_numeric(df["end_station_id"], errors="coerce").astype("Int64")
    df["bike_id"] = pd.to_numeric(df["bike_id"], errors="coerce").astype("Int64")
    df["trip_duration_ms"] = pd.to_numeric(df["trip_duration_ms"], errors="coerce")

    df["trip_duration_min"] = (df["trip_duration_ms"] / 1000 / 60).round(2)
    df["trip_date"] = df["start_timestamp"].dt.date
    df["trip_year"] = df["start_timestamp"].dt.year.astype("Int32")
    df["trip_month"] = df["start_timestamp"].dt.month.astype("Int32")
    df["trip_week"] = df["start_timestamp"].dt.isocalendar().week.astype("Int32")
    df["trip_day"] = df["start_timestamp"].dt.day_name()
    df["trip_hour"] = df["start_timestamp"].dt.hour.astype("Int32")

    df = df.drop_duplicates(subset=["trip_id"])

    ordered_columns = [
        "trip_id",
        "start_timestamp",
        "end_timestamp",
        "trip_date",
        "trip_year",
        "trip_month",
        "trip_week",
        "trip_day",
        "trip_hour",
        "start_station_id",
        "start_station_name",
        "end_station_id",
        "end_station_name",
        "bike_id",
        "bike_model",
        "trip_duration_text",
        "trip_duration_ms",
        "trip_duration_min",
    ]

    return df[ordered_columns]


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(RAW_PATH)
    transformed = transform_trips(df)

    print("\n=== TRANSFORMED HEAD ===")
    print(transformed.head())

    print("\n=== TRANSFORMED INFO ===")
    print(transformed.info())

    print("\n=== ROW COUNT ===")
    print(len(transformed))

    sys.stdout.flush()
    try:
        transformed.to_parquet(OUTPUT_PATH, index=False, engine="pyarrow")
    except ImportError as exc:
        raise SystemExit(
            "Parquet write requires 'pyarrow' (recommended) or 'fastparquet'. "
            "Install dependencies with: pip install -r requirements.txt"
        ) from exc
    print(f"\nSaved parquet to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
