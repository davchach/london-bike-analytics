from google.cloud import bigquery

PROJECT_ID = "davchach-london-bike-analytics"
DATASET_ID = "bike_staging"
TABLE_ID = "stg_bike_trips"
GCS_URI = "gs://davchach-london-bike-analytics-lake/silver/trips/JourneyDataExtract16Dec2025-31Dec2025.parquet"


def main():
    client = bigquery.Client(project=PROJECT_ID)

    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.PARQUET,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )

    load_job = client.load_table_from_uri(
        GCS_URI,
        table_ref,
        job_config=job_config,
    )

    load_job.result()

    table = client.get_table(table_ref)

    print(f"Loaded {table.num_rows} rows into {table_ref}")
    print(f"Schema columns: {len(table.schema)}")


if __name__ == "__main__":
    main()