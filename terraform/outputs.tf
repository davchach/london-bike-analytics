output "bucket_name" {
  value = google_storage_bucket.data_lake.name
}

output "bike_raw_dataset" {
  value = google_bigquery_dataset.bike_raw.dataset_id
}

output "bike_staging_dataset" {
  value = google_bigquery_dataset.bike_staging.dataset_id
}

output "bike_mart_dataset" {
  value = google_bigquery_dataset.bike_mart.dataset_id
}