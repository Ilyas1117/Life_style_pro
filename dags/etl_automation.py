from load import load_data_to_postgres
from transform import transform_data
from extract import extract_data
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '../scripts'))


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=3),
}

with DAG(
    dag_id='etl_fintech_pipeline',
    default_args=default_args,
    description='Daily ETL pipeline for health lifestyle dataset',
    schedule_interval='@daily',
    start_date=datetime(2025, 10, 1),
    catchup=False,
    tags=['etl', 'fintech'],
) as dag:

    extract_task = PythonOperator(
        task_id='extract_data',
        python_callable=extract_data,
        op_args=['/opt/airflow/data/health_lifestyle_dataset.csv',
                 '/opt/airflow/data/raw_data.csv']
    )

    transform_task = PythonOperator(
        task_id='transform_data',
        python_callable=transform_data,
        op_args=['/opt/airflow/data/raw_data.csv',
                 '/opt/airflow/data/cleaned_data.csv']
    )

    load_task = PythonOperator(
        task_id='load_to_postgres',
        python_callable=load_data_to_postgres,
        op_args=[
            '/opt/airflow/data/cleaned_data.csv',
            'health_lifestyle',
            'postgresql://airflow:airflow@postgres:5432/airflow'
        ]
    )

    extract_task >> transform_task >> load_task
