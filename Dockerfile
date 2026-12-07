FROM apache/airflow:2.10.3-python3.12
RUN python -m venv /opt/airflow/dbt_venv && \
    /opt/airflow/dbt_venv/bin/pip install --no-cache-dir dbt-core==1.9.0 dbt-postgres==1.9.0