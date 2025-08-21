# Demonstrate Key asyncio Concepts

## 1.Synchronous vs Asynchronous Functions

### Fetch URL data synchronously and asynchronously

**Synchronous Version**

The synchronous version uses the requests library to fetch weather data for each city one after the other, blocking until each request completes before moving to the next.

**Performance**

- Total time is approximately equal to the sum of all individual requests.

- Each request waits for the previous one to finish (blocking).

**Asynchronous Versin**

The asynchronous version uses httpx.AsyncClient to launch all HTTP requests concurrently, allowing them to run in parallel and significantly reduce total execution time.

**Performance**

- Total time is approximately equal to the longest individual request, not the sum.

- Requests are non-blocking and run concurrently.

## Comparison

| Feature         | Synchronous                        | Asynchronous                                |
| --------------- | ---------------------------------- | ------------------------------------------- |
| Library Used    | `requests`                         | `httpx.AsyncClient`                         |
| Execution Style | Sequential, blocking               | Concurrent, non-blocking                    |
| Time Taken      | Slower (linear increase)           | Faster (parallel execution)                 |
| Code Complexity | Simpler, easier to read            | Slightly more complex, uses `async`/`await` |
| When to Use     | Few requests, simplicity preferred | Many I/O-bound tasks, performance needed    |

## 2. Await and Awaitable

### Write a function that simulates delay using await asyncio.sleep()

**Objective**

To demonstrate the concept of `await` and `awaitable` in Python using a real-world simulation: multiple tasks with different delays running concurrently.

**Key Concepts**

- `await`: Pauses the execution of a coroutine until the awaitable completes. It only works inside `async def` functions.

- Awaitable: Any object that can be awaited — such as coroutines or objects with `__await__()`  eg., `asyncio.sleep()`.

In this task:
- `asyncio.sleep(delay)` is an **awaitable** that simulates a non-blocking delay.

- `await asyncio.sleep(delay)` is used inside an `async def` to pause that specific coroutine.

## 3.Futures Object

### Use asyncio.Future() with manual set_result()


**Objective**

To demonstrate the use of `asyncio.Future()` to simulate a real-world scenario where a customer is waiting for an order, and the delivery system sets the result after some delay.

**Key Concepts**

- `asyncio.Future`: A low-level awaitable object representing a result that may not be available yet.

- `set_result(value)`: Manually sets the result of a future. Once set, the future is marked as "done", and any `await` on it returns the result.
- Real-world analogy: A customer places an order and waits. The delivery agent fulfills the order and notifies the customer.

## 4.Tasks

### Schedule multiple I/O coroutines using asyncio.create_task()

**Objective**

To demonstrate the use of `asyncio.create_task()` to schedule multiple asynchronous I/O tasks concurrently.  
The real-world scenario here is downloading multiple files with different durations.

**Key Concepts**

- `asyncio.create_task()`: Used to schedule the execution of a coroutine concurrently.
- Each task is run independently and can proceed even if others are still pending.
- I/O-bound task simulation is done using `asyncio.sleep()` with a random delay.

## 5.Executors

### Offload CPU-bound task to ThreadPoolExecutor using loop.run_in_executor

**Objective**

To demonstrate how to offload CPU-bound functions to a separate thread using `asyncio` and `ThreadPoolExecutor`.  
The example simulates calculating large factorials in parallel without blocking the main event loop.


**Key Concepts**

- CPU-bound tasks: Operations that require heavy computation and can block the main thread.
- ThreadPoolExecutor: A way to run blocking (synchronous) code in a separate thread.
- `loop.run_in_executor()`: Offloads a synchronous function to an executor (thread or process), allowing async code to continue running.





