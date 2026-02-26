from datetime import datetime as dt
from airflow.models import DAG
from airflow.providers.standard.operators.bash import BashOperator

default_args ={
    "owner": "Tamara",
    "depends_on_past": False,
    "start_date": dt(2026,2,25)
}

dag = DAG('get_weather', default_args=default_args, schedule='*/30 * * * *', catchup=False,
          max_active_tasks=1, max_active_runs=1, tags=['Test'])

extract_weather = BashOperator(
    task_id = 'task1_run',
    bash_command='python3 /home/max/Toma/python/airflow/scripts/dag1/task1.py',
    dag=dag
)

finish_print = BashOperator(
    task_id = 'task2_run',
    bash_command='python3 /home/max/Toma/python/airflow/scripts/dag1/task2.py',
    dag=dag
)