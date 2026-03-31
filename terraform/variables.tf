variable "project_id" {
  description = "GCP project ID"
  type        = string
}

variable "region" {
  description = "GCP region"
  type        = string
  default     = "europe-central2"
}

variable "location" {
  description = "GCP location for GCS and BigQuery"
  type        = string
  default     = "EU"
}

variable "bucket_name" {
  description = "Name of the GCS bucket for the data lake"
  type        = string
}