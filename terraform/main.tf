terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_storage_bucket" "data_lake" {
  name                        = var.bucket_name
  location                    = var.location
  force_destroy               = true
  uniform_bucket_level_access = true

  public_access_prevention = "enforced"

  versioning {
    enabled = true
  }
}

resource "google_storage_bucket_object" "raw_placeholder" {
  name    = "raw/trips/.keep"
  bucket  = google_storage_bucket.data_lake.name
  content = "placeholder"
}

resource "google_storage_bucket_object" "silver_placeholder" {
  name    = "silver/trips/.keep"
  bucket  = google_storage_bucket.data_lake.name
  content = "placeholder"
}

resource "google_bigquery_dataset" "bike_raw" {
  dataset_id  = "bike_raw"
  location    = var.location
  description = "Raw London bike trips dataset"
}

resource "google_bigquery_dataset" "bike_staging" {
  dataset_id  = "bike_staging"
  location    = var.location
  description = "Staging dataset for transformed London bike trips"
}

resource "google_bigquery_dataset" "bike_mart" {
  dataset_id  = "bike_mart"
  location    = var.location
  description = "Mart dataset for dashboard-ready London bike analytics"
}