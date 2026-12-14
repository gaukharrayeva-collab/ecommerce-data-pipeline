
import pendulum

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="ecommerce_data_pipeline",
    description="Automated E-commerce ETL Pipeline",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    schedule="@daily",
    catchup=False,
    max_active_runs=1,
    tags=["ecommerce", "etl", "data-engineering"],
) as dag:

    extract_transform = BashOperator(
        task_id="extract_transform",
        bash_command="cd /opt/project && python src/etl.py",
    )

    data_quality = BashOperator(
        task_id="data_quality",
        bash_command="cd /opt/project && python tests/test_data_quality.py",
    )

    load_to_postgres = BashOperator(
        task_id="load_to_postgres",
        bash_command="cd /opt/project && python src/load_to_db.py",
    )

    extract_transform >> data_quality >> load_to_postgres
