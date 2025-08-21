# Performance Report: Threading vs Async (Split vs Line-by-Line)

This section summarizes performance results of three line-counting strategies applied to 50 text files (1000 lines each):

- **Threading** with `threading.Thread`
- **AsyncIO (full read + splitlines)** using `aiofiles`
- **AsyncIO (line-by-line)** using `aiofiles` and `async for`

---

### Threading Summary

- Each file counted using a separate thread.
- Line count per file: 1000
- Total threads: **50**
- **Total time taken**: **~0.0105 seconds**
- **Memory used**: **~11.63 MB**

**Observation**: Threading had **the fastest execution time** and **lowest memory footprint**. This is ideal for I/O-bound workloads like file reading.

---

### AsyncIO (Read All + Split) Summary

- Each file read fully using `await f.read()`, then line count with `splitlines()`.
- Tasks created: **50**
- **Total time taken**: **~0.0126 seconds**
- **Memory used**: **~21.5 MB**

**Observation**: Performs slightly slower than threading but still fast. Memory usage is **higher** than threading due to loading all file contents into memory simultaneously.


### AsyncIO (Line-by-Line Read) Summary

- Used `async for line in f` to read each file line-by-line.
- Tasks created: **50**
- **Total time taken**: **~1.75 seconds**
- **Memory used**: **~21.5 MB**

**Observation**: **Significantly slower** due to I/O await overhead per line. Suitable only when memory constraints prevent reading full files at once or when files are too large.


### File-Level Timings (Selected Samples)

| File                | Threaded (s) | Async (Full Read) (s) | Async (Line-by-Line) (s) |
|---------------------|--------------|------------------------|---------------------------|
| test_file_6.txt     | 0.0012       | 0.0104                 | 1.7557                    |
| test_file_17.txt    | 0.0010       | 0.0120                 | 1.7554                    |
| test_file_31.txt    | 0.0004       | 0.0102                 | 1.7538                    |
| test_file_40.txt    | 0.0005       | 0.0095                 | 1.7529                    |


### Final Verdict

| Strategy                | Speed       | Memory Usage | Suitability                        |
|------------------------|-------------|---------------|-------------------------------------|
| Threading              |  Fastest   | Low        | Best for I/O-bound, moderate files  |
| Async (read + split)   | Medium    | Higher     | Good if working within async apps   |
| Async (line-by-line)   | Slowest   | Higher     | Only if files are too large to load |


### Key Takeaways

- **Threading** remains the most efficient solution for this specific I/O-heavy task.
- **AsyncIO** is more useful in fully asynchronous environments (e.g., web servers).
- **Avoid `async for` line-by-line** reading unless memory constraints demand it.


