from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "aaron",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="france_energy_elt_pipeline",
    default_args=default_args,
    description="Automated ELT pipeline for French Regional Electricity Data (ODRE -> Postgres -> dbt)",
    schedule="@hourly",
    start_date=datetime(2026, 12, 1),
    catchup=False,
    tags=["france-energy", "elt", "dbt"],
) as dag:

    extract_and_load = BashOperator(
        task_id="extract_and_load_raw",
        bash_command="python /opt/airflow/scripts/extract_load.py",
    )

    dbt_run = BashOperator(
        task_id="dbt_run_models",
        bash_command="/opt/airflow/dbt_venv/bin/dbt run --project-dir /opt/airflow/energy_dbt --profiles-dir /opt/airflow/energy_dbt",
    )

    dbt_test = BashOperator(
        task_id="dbt_test_quality",
        bash_command="/opt/airflow/dbt_venv/bin/dbt test --project-dir /opt/airflow/energy_dbt --profiles-dir /opt/airflow/energy_dbt",
    )

    extract_and_load >> dbt_run >> dbt_test