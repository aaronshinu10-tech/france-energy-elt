# French Regional Electricity ELT & Analytics Platform

An automated end-to-end ELT data engineering and analytics pipeline ingesting real-time regional electricity data from France's **ODRE (Open Data Réseaux Énergies — RTE éCO2mix)** API into a containerized **PostgreSQL** data warehouse, modeled into a Star Schema with **dbt Core**, orchestrated via **Apache Airflow**, and visualized in **Power BI**.

---

## System Architecture

\\\	ext
ODRE éCO2mix REST API (data.gouv.fr)
        │
        ▼  (Python: Requests + Pandas + SQLAlchemy)
PostgreSQL 15 Warehouse [Schema: raw]
        │
        ▼  (dbt Core: Staging Views + Star Schema Marts + SQL Window Functions)
PostgreSQL 15 Warehouse [Schema: analytics]
        │
        ├──▶ dbt Schema & Referential Integrity Tests (6 Automated Checks)
        │
        ▼  (Orchestrated @hourly via Apache Airflow DAG)
Power BI Executive Dashboard (Star Schema Import)
\\\

---

## Pipeline Results & Visual Outputs

### 1. Power BI Executive Grid Dashboard
Tracks real-time regional power consumption, renewable energy share, generation mix by source (Nuclear, Renewable, Thermal) across all 12 metropolitan French regions, and actual vs. 1-hour rolling average demand.

![Power BI Executive Energy Dashboard](dashboard/dashboard_preview.png)

### 2. Automated Apache Airflow ELT Orchestration
Runs hourly (\rance_energy_elt_pipeline\) across three sequential tasks: \extract_and_load_raw\ -> \dbt_run_models\ -> \dbt_test_quality\.

![Airflow ELT DAG Run](dashboard/airflow_dag_success.png)

---

## Tech Stack
* **Ingestion:** Python 3.12 (\equests\, \pandas\, \sqlalchemy\, \psycopg2\)
* **Data Warehouse:** PostgreSQL 15 (Dockerized, \aw\ and \nalytics\ schemas)
* **Transformation & Data Quality:** dbt Core (\dbt-postgres==1.9.0\), SQL Window Functions (\ROWS BETWEEN 3 PRECEDING AND CURRENT ROW\), automated \unique\, \
ot_null\, and \elationships\ tests
* **Orchestration:** Apache Airflow 2.10 (Custom Docker image running \@hourly\)
* **Business Intelligence:** Power BI Desktop (Dimensional Star Schema modeling)

---

## Data Warehouse Schema (\nalytics\)
| Model | Type | Description |
| :--- | :--- | :--- |
| \stg_energy\ | View | Standardizes French source fields (\code_insee_region\, \libelle_region\, \consommation\, \
ucleaire\, \eolien\, \solaire\, \hydraulique\, \	hermique\) and handles nulls with \COALESCE\. |
| \dim_regions\ | Table | Deduplicated French administrative regions keyed by \egion_code\. |
| \ct_energy_metrics\ | Table | Regional electricity consumption, nuclear/thermal/renewable generation mix, renewable share percentage, and 1-hour rolling average demand. |

---

## Quick Start

1. **Start the Docker Stack (PostgreSQL, pgAdmin, Airflow):**
   \\\ash
   docker compose up -d --build
   \\\
2. **Trigger the Pipeline in Airflow:**
   * Open \http://localhost:8080\, unpause \rance_energy_elt_pipeline\, and trigger a run.
3. **Open the Power BI Dashboard:**
   * Open \dashboard/france_energy_dashboard.pbix\ in Power BI Desktop (connected to \localhost:5433\, database \energy_dw\).