from datetime import datetime

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

default_args = {
    "owner": "dawid",
}

with DAG(
    dag_id="london_bike_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 3, 1),
    schedule=None,
    catchup=False,
    tags=["zoomcamp", "gcp", "dbt"],
) as dag:

    transform_trips = BashOperator(
        task_id="transform_trips",
        bash_command="cd /opt/project && python ingestion/transform_trips.py",
    )

    upload_to_gcs = BashOperator(
        task_id="upload_to_gcs",
        bash_command="cd /opt/project && python ingestion/upload_to_gcs.py",
    )

    load_to_bigquery = BashOperator(
        task_id="load_to_bigquery",
        bash_command="cd /opt/project && python ingestion/load_to_bigquery.py",
    )

    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command="cd /opt/project && dbt run --project-dir london_bike_dbt",
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command="cd /opt/project && dbt test --project-dir london_bike_dbt",
    )

    transform_trips >> upload_to_gcs >> load_to_bigquery >> dbt_run >> dbt_test