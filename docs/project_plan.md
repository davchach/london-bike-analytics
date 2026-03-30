# Project Plan

## Goal
Build an end-to-end batch pipeline for TfL Santander Cycle Hire data and expose insights in a dashboard.

## Main stages
1. Project setup and repository structure
2. Dataset analysis
3. GCP infrastructure provisioning with Terraform
4. Data ingestion to GCS
5. Data cleaning and conversion to Parquet
6. Loading data into BigQuery
7. dbt transformations
8. Kestra orchestration
9. Streamlit dashboard
10. Final documentation and deployment

## Target dashboard tiles
1. Top 10 start stations by number of trips
2. Trip volume over time