import asyncio
from concurrent.futures import ThreadPoolExecutor
import time
import math
def sync_calculate_factorial(n):
    print(f'calculating factorial of {n}')
    time.sleep(2)
    return math.factorial(n)
async def main():
    loop=asyncio.get_event_loop()
    with ThreadPoolExecutor() as executor:
        tasks=[loop.run_in_executor(executor,sync_calculate_factorial,n) for n in [100,200,300]]
        results=await asyncio.gather(*tasks)
        for i,res in enumerate(results):
            print(f'result {i+1} calculated length is {len(str(res))}')
if __name__=="__main__":
    asyncio.run(main())