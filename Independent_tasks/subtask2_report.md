# Document Problems with Python Multithreading        

## Key Learnings About Python Threads

- Python threads are ideal for I/O-bound tasks (like file reading/writing) where operations involve waiting.

- All threads share the same memory space, making data sharing easier (but also requiring careful synchronization for writes).

- Threads in Python are lightweight and easy to implement using the threading module.

- Due to Python's Global Interpreter Lock (GIL), threads do not run in true parallelism for CPU-bound operations.

- Using threads can significantly reduce total execution time for tasks involving multiple I/O operations (e.g., reading many files concurrently).

- thread.join() ensures the main program waits for all threads to complete before moving on.

- Timing and memory measurement can help in profiling and optimizing threaded applications.

## Limitations Due to GIL (Global Interpreter Lock)

- In CPython, the Global Interpreter Lock (GIL) ensures that only one thread executes Python bytecode at a time, even on multi-core processors.

- As a result, CPU-bound operations (e.g., heavy calculations) do not benefit from multithreading in Python.

- Multithreading is ideal for I/O-bound tasks (e.g., file reading, network requests), not for CPU-intensive workloads.

- For true parallelism in CPU-bound tasks, consider using the multiprocessing module instead of threading.

## Problems with Python Multithreading

**What is the Global Interpreter Lock (GIL)?**

The Global Interpreter Lock (GIL) is a mechanism in CPython (the standard Python implementation) that allows only one thread to execute Python bytecode at a time, even if multiple threads are running.

It’s mainly used to protect access to Python objects and ensure memory safety in a multithreaded environment.

**How GIL Impacts Multithreading**

Due to the GIL, Python threads cannot achieve true parallelism for CPU-bound tasks.

Even on a multi-core system, only one thread runs at a time, meaning CPU-intensive code doesn’t run faster with multiple threads.

This limits the performance benefits of using threads for tasks like:

Mathematical computations

Data processing loops

Image processing or video encoding in pure Python

**Why Threads Don't Always Speed Up Python Programs**

If a program is CPU-bound, threading may introduce overhead instead of speeding things up.

Thread creation and context switching cost CPU time and memory, which might slow down execution rather than helping.

**When to Use Python Threads**

Multithreading is still useful in specific cases:

I/O-bound tasks benefit the most:

Reading or writing many files concurrently

Making API requests or network calls

Waiting for user input or external devices

While one thread is waiting (e.g., for disk or network), another can continue executing.

**Example**

In this project [Independent_tasks/subtask1_report.md](./Independent_tasks/subtask1_report.md):

Each thread reads a file and counts lines — a file I/O operation.

Python threads can switch efficiently between these tasks, which is why this program saw performance gains despite the GIL.