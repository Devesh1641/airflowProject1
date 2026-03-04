#!/usr/bin/env python3
import sys
from pathlib import Path

def analyze_file(file_path):
    """
    Parse a single Airflow log file and extract ERROR entries.

    Returns:
        count (int): number of ERROR lines
        errors (list[str]): list of error message lines
    """
    error_count = 0
    error_messages = []

    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                # Airflow log format example:
                # [2020-10-03 16:42:53,667] {taskinstance.py:1150} ERROR- No columns to parse from file
                if "ERROR" in line:
                    error_count += 1
                    error_messages.append(line.strip())
    except Exception as e:
        # If a file cannot be read, treat it as an error entry
        error_messages.append(f"Could not read file {file_path}: {e}")
        error_count += 1

    return error_count, error_messages


def main(log_root):
    """
    Walk the Airflow log directory, analyze all .log files,
    and print cumulative error statistics.
    """
    log_root = Path(log_root)

    if not log_root.exists():
        print(f"Log directory does not exist: {log_root}")
        sys.exit(1)

    # Recursively find all .log files
    log_files = list(log_root.rglob("*.log"))

    total_errors = 0
    all_error_messages = []

    for file in log_files:
        count, errors = analyze_file(file)
        total_errors += count
        all_error_messages.extend(errors)

    print("\n==================== LOG ANALYSIS REPORT ====================")
    print(f"Log directory analyzed: {log_root}")
    print(f"Total log files scanned: {len(log_files)}")
    print(f"Total number of errors: {total_errors}")
    print("--------------------------------------------------------------")

    if total_errors > 0:
        print("\nError Messages:")
        for msg in all_error_messages:
            print(msg)
    else:
        print("No errors found in any log file.")

    print("==============================================================\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 log_analyzer.py /path/to/airflow/logs")
        sys.exit(1)

    main(sys.argv[1])