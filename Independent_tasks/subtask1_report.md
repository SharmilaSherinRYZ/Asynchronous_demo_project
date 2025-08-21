#  Python Threading Report

## What I Implemented

I created a Python script multithread_line_count.py that demonstrates the use of multithreading for an I/O-bound task. The script does the following:

**1. Folder & File Generator**

- Creates a folder named `test_folder` containing 50 text files.
- Each file is populated with 1,000 lines of dummy text.
- This setup ensures the task is reproducible and does not rely on external data.

**2. Thread Worker Function**

**Thread Worker Function**

- Each thread reads a file and counts the number of lines.
- Logs the execution time for processing each file using `time.perf_counter()`.
- Aggregates the line counts from all threads.
- Handles exceptions to ensure robust execution.
- Uses thread-safe mechanisms to update shared counters.
- Outputs per-thread statistics for analysis.

**3. Main Thread Manager**

- Creates and starts one thread for each file in the folder.
- Waits for all threads to complete using `join()`.
- Logs the following metrics:
    - Total number of threads used.
    - Total execution time across all files.
    - Total number of lines counted.
    - Memory usage of the process (using `psutil`).

## Execution Summary and Performance Metrics

- Total number of files: **50**
- Each file contains: **1,000 lines**
- Total lines processed: **50,000**
- Threads used: **50 (1 per file)**
- **Time taken** to count each file is in the range of `0.001 and 0.01 seconds` 
- **Total time taken** to count all lines: `0.0730 seconds`
- **Memory used by the process**: `11.6250 MB`
