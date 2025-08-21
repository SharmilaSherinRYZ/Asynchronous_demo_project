# Coroutine vs Subroutine

## What is a Subroutine (Standard Function)?

A subroutine is a block of reusable code that performs a specific task. In Python, this is defined using the def keyword. When called, it runs from start to finish synchronously.

```
def greet():

    print("Hello")
```
- Runs in a straight line, one step after another.

- Cannot be paused in the middle.

- Does not yield control back to the caller until it finishes.

## What is a Coroutine (async def)?

A coroutine is a special type of function that allows asynchronous, non-blocking execution. It is defined using async def.

```
async def greet():
    print("Hello")
```
- Can be paused and resumed.

- Must be awaited to execute: await greet().

- Designed for concurrent operations (e.g., I/O tasks, timers, etc.) without using threads.

## How Can Coroutines Be Paused and Resumed?

Coroutines are paused using the await keyword. When a coroutine reaches an await, it yields control to the event loop, allowing other coroutines to run.

```
import asyncio

async def say_hello():
    print("Start")
    await asyncio.sleep(1)  # Pauses here for 1 second
    print("End")
```
- await asyncio.sleep(1) pauses the coroutine for 1 second.

- During the pause, other coroutines can run.

- Once the awaited task finishes, the coroutine resumes from where it left off.


# Summary Table


| Feature           | Subroutine (`def`)   | Coroutine (`async def`)    |
|-------------------|----------------------|-----------------------------|
| Executes sync     | ✅ Yes               | 🚫 No                       |
| Executes async    | 🚫 No                | ✅ Yes                      |
| Can pause/resume  | 🚫 No                | ✅ Yes (via `await`)        |
| Suitable for I/O  | 🚫 Blocking          | ✅ Non-blocking             |
