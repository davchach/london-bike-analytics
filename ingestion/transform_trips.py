from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw/trips")
SILVER_DIR = Path("data/silver/trips")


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

    # Keep IDs numeric but allow missing values (Int64/Int32 are nullable dtypes).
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


def process_file(input_path: Path, output_path: Path) -> None:
    df = pd.read_csv(input_path)
    transformed = transform_trips(df)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        transformed.to_parquet(output_path, index=False, engine="pyarrow")
    except ImportError as exc:
        raise SystemExit(
            "Parquet write requires 'pyarrow' (recommended) or 'fastparquet'. "
            "Install dependencies with: python -m pip install -r requirements.txt"
        ) from exc

    print(f"Processed: {input_path.name} -> {output_path.name} ({len(transformed)} rows)")


def main():
    if not RAW_DIR.exists():
        raise FileNotFoundError(f"Raw directory not found: {RAW_DIR}")

    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in: {RAW_DIR}")

    SILVER_DIR.mkdir(parents=True, exist_ok=True)

    for csv_file in csv_files:
        output_file = SILVER_DIR / f"{csv_file.stem}.parquet"
        process_file(csv_file, output_file)

    print("\nAll files processed successfully.")


if __name__ == "__main__":
    main()
