# Conclusion: Comparing Synchronous vs Asynchronous HTTP Requests (with httpx)

This experiment demonstrates the performance benefits of asynchronous programming when making multiple HTTP requests, especially using Python's asyncio and the httpx library.

We built two Python scripts that each fired 10 requests to a Django endpoint with a 2-second delay:

- Script A (Synchronous) used the requests library.

- Script B (Asynchronous) used httpx.AsyncClient with asyncio.

## Observed Results:

| Approach     | Each Request Duration | Total Execution Time |
| ------------ | --------------------- | -------------------- |
| Synchronous  | ~2 seconds           | **\~20 seconds**     |
| Asynchronous | ~2 seconds           | **\~2–3 seconds**    |

## Key Takeaways:

- In the synchronous version, requests are sent one after another, blocking the process until each response returns. This causes a total runtime proportional to the number of requests.

- In the asynchronous version with httpx.AsyncClient, all requests are sent concurrently, allowing them to complete in parallel, drastically reducing the total time.

- This demonstrates the power of concurrency in handling I/O-bound operations, like network communication, without needing multiple threads or processes.

## Final Verdict:

Using httpx.AsyncClient with asyncio is a highly effective way to perform multiple HTTP requests concurrently. It's ideal for:

- High-throughput APIs

- Scrapers

- Microservices

Any workload where waiting on network responses is the bottleneck

In short, async + httpx = faster, scalable, and more efficient Python code.
