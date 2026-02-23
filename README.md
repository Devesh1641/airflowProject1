Airflow: marketvol DAG
This repository contains an Airflow DAG that downloads intraday market data for AAPL and TSLA, stages the files by execution date, and runs a simple query across both datasets.

Files:

dags/airflow_stock.py — main DAG implementing tasks t0..t5.
DAG summary (task ids):

t0: Create temporary directory for the run: /tmp/data/{{ ds }}
t1: Download AAPL 1-minute data for {{ ds }} into /tmp/data/{{ ds }}
t2: Download TSLA 1-minute data for {{ ds }} into /tmp/data/{{ ds }}
t3: Move AAPL file from /tmp/data/{{ ds }} → /opt/airflow/data/{{ ds }}
t4: Move TSLA file from /tmp/data/{{ ds }} → /opt/airflow/data/{{ ds }}
t5: Run a Python query that reads both CSVs from /opt/airflow/data/{{ ds }} and prints simple metrics.
How it works

The DAG uses BashOperator for directory creation and file moves, and PythonOperator to download data using yfinance.
Downloaded CSVs are saved without headers and timestamped: <SYMBOL>_YYYYmmdd_HHMMSS.csv.
The query task reads the latest files for each symbol in the final data directory and computes average closing prices as an example.
Requirements

Python packages: see requirements.txt (ensure yfinance, pandas, and apache-airflow are available).
**Local testing

Ensure Airflow is installed and your environment has access to yfinance.
Place this repository in your Airflow dags folder (or point Airflow to the workspace).
Trigger the DAG marketvol via the Airflow UI or CLI for a given date.
Example CLI trigger:

airflow dags trigger -e 2026-02-12 marketvol
