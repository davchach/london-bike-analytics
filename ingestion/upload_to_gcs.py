from pathlib import Path
from google.cloud import storage

BUCKET_NAME = "davchach-london-bike-analytics-lake"

RAW_LOCAL_DIR = Path("data/raw/trips")
SILVER_LOCAL_DIR = Path("data/silver/trips")
RAW_GCS_PREFIX = "raw/trips"
SILVER_GCS_PREFIX = "silver/trips"


def upload_file(bucket_name: str, local_path: Path, gcs_path: str) -> None:
    if not local_path.exists():
        raise FileNotFoundError(f"Local file not found: {local_path}")

    client = storage.Client(project="davchach-london-bike-analytics")
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(gcs_path)
    blob.upload_from_filename(str(local_path))

    print(f"Uploaded: {local_path} -> gs://{bucket_name}/{gcs_path}")


def main():
    raw_files = sorted(RAW_LOCAL_DIR.glob("*.csv"))
    silver_files = sorted(SILVER_LOCAL_DIR.glob("*.parquet"))

    if not raw_files:
        raise FileNotFoundError(f"No raw CSV files found in: {RAW_LOCAL_DIR}")

    if not silver_files:
        raise FileNotFoundError(
            f"No silver Parquet files found in: {SILVER_LOCAL_DIR}. "
            "Run: python ingestion/transform_trips.py"
        )

    for path in raw_files:
        upload_file(
            bucket_name=BUCKET_NAME,
            local_path=path,
            gcs_path=f"{RAW_GCS_PREFIX}/{path.name}",
        )

    for path in silver_files:
        upload_file(
            bucket_name=BUCKET_NAME,
            local_path=path,
            gcs_path=f"{SILVER_GCS_PREFIX}/{path.name}",
        )

    print("\nAll files uploaded successfully.")


if __name__ == "__main__":
    main()
