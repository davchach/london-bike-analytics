# 🚲 London Bike Analytics

End-to-end data pipeline on GCP using Airflow, dbt and BigQuery.  
Data is processed from raw CSV files to an analytical dashboard.

This project was built as part of my Data Engineering learning path, focusing on building a complete production-style pipeline.

---

## ⚠️ Before running the pipeline

Place TfL CSV files in:

data/raw/trips/

Example:
data/raw/trips/JourneyDataExtract16Dec2025-31Dec2025.csv

---

## Problem Description

This project analyzes the usage of London’s Santander Cycle Hire system.

The goal is to build a complete end-to-end batch data pipeline that:
- ingests bike trip data from a public dataset,
- stores it in a cloud data lake,
- loads it into a cloud data warehouse,
- transforms it into analytics-ready models,
- and visualizes key insights in a dashboard.

The dashboard answers two main questions:
	1.	How does bike usage change over time?
	2.	Which stations generate the highest number of trips?

⸻

Architecture

TfL Dataset (CSV)
↓
Python Ingestion
↓
Google Cloud Storage (Data Lake)
├── raw/
└── silver/ (Parquet)
↓
BigQuery (Data Warehouse)
├── bike_staging
└── bike_mart
↓
dbt (Transformations)
↓
Airflow (Orchestration)
↓
Streamlit Dashboard

⸻

Tech Stack

Cloud: GCP
Data Lake: Google Cloud Storage
Data Warehouse: BigQuery
IaC: Terraform
Orchestration: Airflow (Docker)
Transformations: dbt Core (BigQuery adapter)
Processing: Python + Pandas
Dashboard: Streamlit

⸻

Dataset

Source: TfL Santander Cycle Hire
Data: bike trips (CSV extracts)
Size: ~200k rows per file
Format: CSV → transformed to Parquet

Note: Data is currently downloaded manually. 
Automating ingestion is planned as a future improvement.
Files are processed using wildcard patterns, allowing multiple CSV files to be ingested.
⸻

Data Pipeline

1. Ingestion
	•	Download raw CSV dataset manually from the TfL website  
    •   Store locally in the project  
    •   Upload raw CSV files to GCS raw/ using the ingestion script

2. Transformation (Python)
	•	Clean column names
	•	Parse timestamps
	•	Compute:
	•	trip duration (minutes)
	•	date features (day, week, hour)
	•	Save as Parquet to silver/

3. Load to BigQuery
	•	Load Parquet files from GCS
	•	Create table:
	•	bike_staging.stg_bike_trips

4. Transformations (dbt)

Models:
	•	stg_bike_trips
	•	mart_daily_trip_volume
	•	mart_top_start_stations

Includes:
	•	tests (not null, unique)
	•	clean schema layer
	•	analytical marts

5. Orchestration (Airflow)

DAG executes full pipeline:

transform_trips
→ upload_to_gcs
→ load_to_bigquery
→ dbt_run
→ dbt_test

Runs inside Docker using Airflow.

### Airflow DAG

![Airflow DAG](docs/images/airflow_dag.png)


6. Dashboard (Streamlit)
	•	KPI metrics
	•	time series of trips
	•	top stations distribution

⸻

Dashboard

The dashboard includes:

Key metrics:
	•	Total trips
	•	Unique start stations
	•	Average trip duration

Charts:
	•	Trips over time (time series)
	•	Top 10 start stations (categorical distribution)


### Dashboard

![Dashboard](docs/images/dashboard.png)

⸻

Data Modeling

Main table:
	•	stg_bike_trips (1 row = 1 trip)

Important fields:
	•	trip_id
	•	start_timestamp
	•	trip_date
	•	start_station_id
	•	start_station_name
	•	trip_duration_min

BigQuery optimization:
	•	Partition: trip_date
	•	Cluster: station IDs

⸻

How to Run
	1.	Clone repo
git clone https://github.com/davchach/london-bike-analytics.git
cd london-bike-analytics

	2.	Setup environment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

	3.	Transform data
python ingestion/transform_trips.py

	4.	Upload to GCS
python ingestion/upload_to_gcs.py

	5.	Load to BigQuery
python ingestion/load_to_bigquery.py

	6.	Run dbt
dbt run --project-dir london_bike_dbt
dbt test --project-dir london_bike_dbt

	7.	Run Airflow
cd airflow
docker compose up -d

Airflow UI: http://localhost:8080

	8.	Run dashboard
streamlit run dashboard/app.py

⸻

Infrastructure (Terraform)

cd terraform
terraform init
terraform apply

⸻

Project Structure

london-bike-analytics/
├── ingestion/
├── dashboard/
├── airflow/
├── terraform/
├── london_bike_dbt/
├── docs/
├── data/
│   ├── raw/
│   └── silver/
├── requirements.txt
└── README.md

⸻

Key Learnings
	•	Building end-to-end pipelines in GCP
	•	Data lake vs data warehouse architecture
	•	dbt modeling and testing
	•	Workflow orchestration with Airflow
	•	Containerized data pipelines with Docker

⸻

Future Improvements
	•	Automate ingestion (API instead of manual download)
	•	Add CI/CD pipeline
	•	Deploy Streamlit dashboard publicly
	•	Add monitoring and alerting
	•	Expand analytical models

⸻

👤 Author

Dawid Chachurski

⸻

Notes

This project demonstrates a production-style data pipeline using modern data engineering tools and best practices.
