# London Bike Analytics

## Problem Description

This project analyzes the usage of London's Santander Cycle Hire system.

The goal is to build an end-to-end batch data pipeline that ingests bike trip data, stores it in a cloud data lake, loads it into a cloud data warehouse, transforms it into analytics-ready models, and serves a dashboard for visualization.

The dashboard focuses on two main questions:
1. How does bike usage change over time?
2. Which stations generate the highest trip volume?

## Architecture

Source data (TfL Santander Cycle Hire trips)
→ Python ingestion
→ Google Cloud Storage (raw / silver)
→ BigQuery (staging / marts)
→ dbt transformations
→ Streamlit dashboard

## Tech Stack

- Dataset: TfL Santander Cycle Hire trips
- Pipeline type: Batch
- Cloud: Google Cloud Platform (GCP)
- Data Lake: Google Cloud Storage (GCS)
- Data Warehouse: BigQuery
- Infrastructure as Code: Terraform
- Orchestration: Kestra
- Transformations: dbt Core
- Dashboard: Streamlit

## Project Structure

```text
london-bike-analytics/
├── terraform/
├── ingestion/
├── orchestration/
├── dbt/
├── dashboard/
├── docs/
├── tests/
├── requirements.txt
├── .gitignore
├── Makefile
└── README.md
