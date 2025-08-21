# Exploring Multithreading & Asyncio in Python

This project is a hands-on exploration of Python’s concurrency models—synchronous execution, multithreading, and asynchronous programming with asyncio. The goal is to understand the strengths and limitations of each approach, especially in I/O-bound scenarios.
Through a set of Python scripts and a minimal Django application, we:

- Compare synchronous, threaded, and async execution for real-world use cases like line counting and API calls.

- Demonstrate how Python’s GIL limits multithreading for CPU-bound tasks, but not for I/O-bound workloads.

- Build an async-enabled Django endpoint (/delay?time=x) to simulate network latency.

- Run experiments with synchronous (requests) vs asynchronous (aiohttp) HTTP clients.

- Explore key asyncio concepts such as await, Future, Tasks, and executors.

# Subtask 1

## What I Implemented

I created a Python script multithread_line_count.py that demonstrates the use of multithreading for an I/O-bound task. 

For a **detailed explanation** of the implementation and results, please see the [Independent_tasks/subtask1_report.md](./Independent_tasks/subtask1_report.md)document.

## Summary of subtask 1

From the execution output, I observed that Python successfully created 50 threads to process 50 files in parallel. Each file contained 1,000 lines, leading to a total of 50,000 lines counted. The total processing time was only 0.01 seconds, and the memory usage was around 11.6 MB.

This shows how Python can handle I/O-bound tasks efficiently using multithreading, since multiple files are read concurrently without waiting. However, due to the Global Interpreter Lock (GIL), multithreading in Python is not ideal for CPU-bound tasks. It is best suited for operations like file I/O, network requests, or database access, where waiting times dominate.

# Subtask 2

In this task, I explored the limitations of Python multithreading:

- Explained how the **Global Interpreter Lock (GIL)** restricts true parallel execution of threads.
- Highlighted why threads don’t always speed up Python programs, especially for CPU-bound tasks.
- Added notes and examples where multithreading is still useful, such as for **I/O-bound tasks** (file handling, API calls, etc.).

A detailed explanation is provided in [subtask1_multi_threading](/Independent_tasks/subtask1_multi_threading.py).

# Subtask 3

In this subtask, I explored the differences between a **subroutine (standard function)** and a **coroutine (`async def`)**.  
- A subroutine runs from start to finish without interruption.  
- A coroutine can be **paused and resumed**, making it useful for asynchronous tasks.  

For a **detailed explanation**, see the [subtask3_CoroutinevsSubroutine](./Independent_tasks/subtask3_CoroutinevsSubroutine.md) file.

# Subtask 4

In this task, I documented common cases of I/O delays in Python, including:

- **API calls (HTTP requests)** where the program waits for responses from external servers.  
- **Reading large files from disk**, which can block execution until the data is fully loaded.  
- **Database queries**, where the program must wait for the DB engine to return results.

A detailed explanation with examples is provided in [Independent_tasks/subtask4_IO_delay_with_eg](./Independent_tasks/subtask4_IO_delay_with_eg.md)

# Subtask 5

Created a Django project with an async endpoint /delay?time=x.

The view [views](./subtask_5_delay_project/subtask5_delay_api/views.py) uses await asyncio.sleep(x) to simulate a non-blocking delay and returns a JSON response with status 200.

Added DelayView in views.py and mapped it in urls.py.

Tested the endpoint using an async client [[subtask5_test_client](django_depend_scripts/subtask5_test_client.py)] with httpx:

Sends request to /delay?time=1

Prints HTTP status code and JSON response

Includes error handling for request/response issues.

This demonstrates how Django’s async views can handle delays without blocking, and how to consume them using an async Python client.

# Subtask 6

This task was to compare **synchronous vs asynchronous** request handling in Python.  
I created a simple Django endpoint (`/delay?time=2`) which introduces a 2-second delay for each request.  

- **Script A [subtask5_Synchronous](./django_depend_scripts/subtask6_synchr_scriptA.py)**:  
  Used the `requests` library to fire 10 requests sequentially.  
  - Each request took ~2 seconds.  
  - Total time ≈ 20 seconds.  
  - Logged individual request durations and total script execution time.  

- **Script B [subtask5_Asynchronous](./django_depend_scripts/subtask6_asynchr_scriptB.py)**:  
   Used `asyncio` + `httpx.AsyncClient` to fire 10 requests concurrently.  
  - Each request still took ~2 seconds individually.  
  - But total time dropped to ≈ 2–3 seconds since requests ran in parallel.  
  - Logged individual request durations and total script execution time. 

## Summary of Subtask 6 Results

- **Synchronous (Script A with requests)**
    - Each request waited for the previous one to finish.
    - 10 requests × ~2 seconds each → ~20 seconds total.
    - Execution was strictly sequential.

- **Asynchronous (Script B with httpx.AsyncClient)**

    - All 10 requests were fired concurrently.

    - Each request still took ~2 seconds individually (due to server delay).

    - But since they ran in parallel, total time ≈ 2.1 seconds.

    - Execution order was not sequential (responses returned in mixed order).

This demonstrates why async I/O is far more efficient than sync I/O for network-bound tasks like API calls. 

# Subtask 7

## 1. Synchronous vs Asynchronous Functions

To compare blocking vs non-blocking execution, I fetched weather data for multiple cities.

Synchronous version (using requests) [subtask7_fetchurl_synch](./Independent_tasks/subtask7_fetchurl_synch.py)→ each request waits for the previous one to finish.

Asynchronous version (using httpx.AsyncClient) [subtask7_fetchurl_asynch](./Independent_tasks/subtask7_fetchurl_asynchron.py) → multiple requests are made concurrently using asyncio.gather().

**When running:**
- **Synchronous approach:**  
    - Requests for each city are made one after another.  
    - Each request waits for the previous to complete.  
    - Total execution time is the sum of all individual request times.

- **Asynchronous approach:**  
    - Requests for all cities are made concurrently.  
    - Multiple requests are processed in parallel using asyncio.  
    - Total execution time is close to the longest single request, not the sum.

## 2. Await and Awaitable

To demonstrate the concept of await and awaitable objects, I created a small example
[awaitable](./Independent_tasks/subtask7_awaitable.py) where multiple tasks simulate delays using asyncio.sleep()

**When running:**
- `asyncio.sleep(delay)` is an **awaitable** — it suspends the coroutine without blocking the event loop.
- `await` pauses the coroutine until the awaitable completes.
- By using `asyncio.create_task()`, all three tasks run concurrently.
- Each task takes 3s, 2s, and 1s individually.
- The total runtime is approximately 3s (the longest delay), not the sum of all delays.

## 3. Futures Object

I used asyncio.Future() [future_object_eg](./Independent_tasks/subtask7_future_object.py) to demonstrate how one coroutine can wait for a result that another coroutine provides later.

**When Running**

- `order_future = asyncio.Future()` — creates an empty placeholder for a result.
- `customer_waiting_for_order` awaits the Future and pauses until a result is set.
- `order_delivery` simulates a 2-second delay, then calls `order_future.set_result("order delivered")`.
- Once the Future has a value, the customer coroutine resumes and prints the result.

## Tasks

To demonstrate how to schedule multiple coroutines concurrently, I simulated downloading multiple files using asyncio.create_task() [tasks_eg](./Independent_tasks/subtask7_tasks.py).

**When Running**
- `asyncio.create_task(coro)` schedules a coroutine to run in the background.
- I created 5 download tasks, each simulating different completion times.
- `asyncio.gather(*tasks)` runs all tasks concurrently and waits until all are finished.
- The total runtime is approximately equal to the longest single download, not the sum of all delays.

## 5. Executors

To demonstrate how to handle CPU-bound tasks with asyncio, I offloaded heavy computations (factorial calculation) to a ThreadPoolExecutor using loop.run_in_executor() [executor_eg
](./Independent_tasks/subtask7_executors.py).

**When Running**

- `sync_calculate_factorial(n)` is a CPU-bound function (factorial + time.sleep simulating heavy work).
- Normally, CPU-bound work would block the event loop, preventing async tasks from running.
- `loop.run_in_executor(executor, func, *args)` hands the function to a ThreadPoolExecutor, running it in a separate thread.
- `asyncio.gather(*tasks)` collects results once all computations are done.
- This way, the event loop stays free to handle other async I/O tasks while threads handle CPU-heavy work.

# Subtask 8

Take the original line count script [line_count_threaded](./Independent_tasks/subtask1_multi_threading.py) and rewrite it using asyncio + aiofiles.
Then compare performance (time + memory usage) between threaded and async approaches.

**1. Multithreading Version [baseline](./Independent_tasks/subtask1_multi_threading.py)**

Created 50 threads to count lines in 50 files concurrently.

Each thread read the file synchronously line by line.

**Performance:**
- **Total threads created:** 50
- **Total lines counted:** 50,000
- **Time taken per line:** ~0.0005 seconds
- **Total time taken:** 0.0104 seconds
- **Memory used:** 11.5 MB

**Observation**: Very fast for small files due to low I/O overhead.

**2. Async Version [Read_Entire_File_at_Once](./Independent_tasks/subtask8asynchronous_count_reading_at_once.py)**

Used aiofiles to read the entire file into memory asynchronously.

Scheduled 50 tasks with asyncio.create_task() + asyncio.gather().

**Performance:**

- **Total tasks created:** 50
- **Total lines counted:** 50,000
- **Time taken per line:** ~0.010 seconds
- **Total time taken:** 0.0134 seconds
- **Memory used:** 21.25 MB

**Observation:** Slightly slower than threads for this small workload, but scales better for large numbers of files.

3. Async Version [counting_line_by_line](./Independent_tasks/subtask8_async_count_reading_linebyline.py)

Used async for to read files line by line asynchronously.

**Performance:**
- **Total tasks created:** 50
- **Total lines counted:** 50,000
- **Time taken per line:** ~1.86 seconds
- **Total time taken:** ~1.866 seconds
- **Memory used:** 21.375 MB

**Observation:** Much slower due to overhead of async iteration per line. More suitable for very large files where memory efficiency matters.

A detailed explanation is given in the [subtask8_report](./Independent_tasks/subtask8_report.md)

## How to Run Using Docker

**1. Independent Tasks (No Server Required)**

- These tasks run standalone without any server dependency.

**Steps:**

- Navigate to the directory with your Dockerfile for independent tasks.

    `cd Independent_tasks`

- Build the Docker image:
    
    `docker build . -t myscripts`

- Run the container:

`docker run --rm myscripts <script_name>`

Replace <script_name> with the name of the script you want to run.

This will execute the selected independent script inside the container.

**2.Running Server-Dependent Tasks with Docker Compose**

**steps**

 - Navigate to the directory with your docker-compose.yml for dependent tasks.

    - `docker compose run --rm python_scripts <script_name>`

Replace <script_name> with the name of the script you want to run.

This will execute the selected dependent script inside the container.