import time
import random
import threading
from concurrent.futures import ThreadPoolExecutor

# -----------------------------
# Simulation Parameters
# -----------------------------

VALIDATION_WORKLOAD = 30000
COMPUTATION_WORKLOAD = 40000

database = []
db_lock = threading.Lock()


# -----------------------------
# Report Processing Function
# -----------------------------

def process_report(report_id):
    # Simulate validation workload
    total = 0
    for i in range(VALIDATION_WORKLOAD):
        total += (i * report_id) % 7

    # Simulate insurance/damage computation workload
    for i in range(COMPUTATION_WORKLOAD):
        total += (i ** 2) % (report_id + 1)

    # Critical Section (Database Write)
    with db_lock:
        database.append((report_id, total))

    return total


# -----------------------------
# Sequential Execution
# -----------------------------

def run_sequential(num_reports):
    global database
    database = []

    start = time.time()

    for report_id in range(1, num_reports + 1):
        process_report(report_id)

    end = time.time()
    return end - start


# -----------------------------
# Parallel Execution
# -----------------------------

def run_parallel(num_reports, num_threads=4):
    global database
    database = []

    start = time.time()

    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        executor.map(process_report, range(1, num_reports + 1))

    end = time.time()
    return end - start


# -----------------------------
# Benchmarking
# -----------------------------

def benchmark():
    report_sizes = [10, 20, 30, 40, 50]

    print("\nBarangay Agricultural Reporting System Benchmark\n")
    print("{:<15}{:<20}{:<20}{:<10}".format(
        "No. Reports", "Sequential Time (s)", "Parallel Time (s)", "Speedup"
    ))

    for size in report_sizes:
        seq_time = run_sequential(size)
        par_time = run_parallel(size)

        speedup = seq_time / par_time

        print("{:<15}{:<20.4f}{:<20.4f}{:<10.2f}".format(
            size, seq_time, par_time, speedup
        ))


if __name__ == "__main__":
    benchmark()