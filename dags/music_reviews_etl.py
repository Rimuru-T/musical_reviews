from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
import subprocess
import psycopg2
import os

default_args = {
    'owner': 'airflow',
}

# Load raw CSV data into PostgreSQL 'raw.staging_reviews' table
def load_staging():
    conn = psycopg2.connect(
        host="postgres",
        database="music_reviews",
        user="root",
        password="5340"
    )
    cur = conn.cursor()
    
    # Ensure schema exists
    cur.execute ("CREATE SCHEMA IF NOT EXISTS raw;")
    
    # Drop table if it already exists (overwrite behavior)
    cur.execute("DROP TABLE IF EXISTS raw.staging_reviews;")
    
    # Create the staging table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS raw.staging_reviews (
        reviewerID TEXT, 
        asin TEXT, 
        reviewerName TEXT, 
        helpful TEXT,
        reviewText TEXT, 
        overall float8, 
        summary TEXT, 
        unixReviewTime int, 
        reviewTime TEXT
    );
    """)
    
    # Load CSV from local file into the table
    csv_path = "/home/airflow/data/Musical_Instruments_reviews.csv"
    with open(csv_path, "r", encoding="utf-8") as f:
        cur.copy_expert("COPY raw.staging_reviews FROM STDIN WITH CSV HEADER DELIMITER AS ',';", f)
    
    conn.commit()
    cur.close()
    conn.close()

# Run dbt transformations using CLI inside Airflow
def run_dbt():
    subprocess.run(
        ["dbt", "run", "--project-dir", "/home/airflow/dbt_project", "--profiles-dir", "/home/airflow/dbt_project"],
        check=True
    )

# Define Airflow DAG
with DAG(
    "music_reviews_etl",
    default_args=default_args,
    start_date=days_ago(1),
    schedule_interval="@daily",  # Runs daily
    catchup=False,
) as dag:

    # Task 1: Load raw data
    t1 = PythonOperator(task_id="load_staging", python_callable=load_staging)
    
    # Task 2: Run dbt models
    t2 = PythonOperator(task_id="run_dbt", python_callable=run_dbt)

    # Run t2 only after t1
    t1 >> t2
