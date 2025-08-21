import time
import httpx
import asyncio
url='http://127.0.0.1:8000/delay?time=2'
async def fetch(client,i):
    start_time=time.perf_counter()
    response=await client.get(url)
    end=time.perf_counter()
    print(f'request {i+1} took {end-start_time:.2f} seconds')

async def asych_requests():
    print(f'starting asynchronous requests with httpx')
    start_req=time.perf_counter()
    async with httpx.AsyncClient() as client:
        tasks=[fetch(client,i) for i in range(10)]
        await asyncio.gather(*tasks)
    end_req=time.perf_counter()
    print(f'total time taken for asynchronous requests: {end_req-start_req:.2f} seconds')

if __name__=="__main__":
    asyncio.run(asych_requests())