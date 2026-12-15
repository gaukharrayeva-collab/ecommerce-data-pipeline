
import pendulum

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="ecommerce_data_pipeline",
    description="Автоматизированная обработка данных интернет-магазина",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    schedule="*/5 * * * *",
    catchup=False,
    max_active_runs=1,
    tags=["ecommerce", "etl", "data-engineering", "excel"],
) as dag:

    # 1. Извлечение и обработка данных
    extract_transform = BashOperator(
        task_id="extract_transform",
        bash_command="cd /opt/project && python src/etl.py",
    )

    # 2. Проверка качества данных
    data_quality = BashOperator(
        task_id="data_quality",
        bash_command="cd /opt/project && python tests/test_data_quality.py",
    )

    # 3. Загрузка данных в PostgreSQL
    load_to_postgres = BashOperator(
        task_id="load_to_postgres",
        bash_command="cd /opt/project && python src/load_to_db.py",
    )

    # 4. Создание Excel-отчёта
    generate_report = BashOperator(
        task_id="generate_report",
        bash_command="cd /opt/project && python src/generate_report.py",
    )

    # 5. Оформление отчёта и диаграмм
    format_report = BashOperator(
        task_id="format_report",
        bash_command="cd /opt/project && python src/format_report.py",
    )

    # Последовательность выполнения задач
    extract_transform >> data_quality >> load_to_postgres >> generate_report >> format_report
