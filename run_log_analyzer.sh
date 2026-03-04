#!/bin/bash

if [ $# -ne 1 ]; then
  echo "Usage: ./run_log_analyzer.sh /path/to/airflow/logs"
  exit 1
fi

python3 log_analyzer.py "$1"