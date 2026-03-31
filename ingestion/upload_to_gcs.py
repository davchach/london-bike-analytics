from pathlib import Path
from google.cloud import storage

BUCKET_NAME = "davchach-london-bike-analytics-lake"

LOCAL_TO_GCS = [
    {
        "local_path": Path("data/raw/trips/JourneyDataExtract16Dec2025-31Dec2025.csv"),
        "gcs_path": "raw/trips/JourneyDataExtract16Dec2025-31Dec2025.csv",
    },
    {
        "local_path": Path("data/silver/trips/JourneyDataExtract16Dec2025-31Dec2025.parquet"),
        "gcs_path": "silver/trips/JourneyDataExtract16Dec2025-31Dec2025.parquet",
    },
]


def upload_file(bucket_name: str, local_path: Path, gcs_path: str) -> None:
    if not local_path.exists():
        raise FileNotFoundError(f"Local file not found: {local_path}")

    client = storage.Client(project="davchach-london-bike-analytics")
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(gcs_path)
    blob.upload_from_filename(str(local_path))

    print(f"Uploaded: {local_path} -> gs://{bucket_name}/{gcs_path}")


def main():
    for item in LOCAL_TO_GCS:
        upload_file(
            bucket_name=BUCKET_NAME,
            local_path=item["local_path"],
            gcs_path=item["gcs_path"],
        )

    print("\nAll files uploaded successfully.")


if __name__ == "__main__":
    main()