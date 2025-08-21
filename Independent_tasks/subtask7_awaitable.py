#importing all necessary libraries
import asyncio
import time
async def do_work(name,delay):
    print(f'{name} started it will take {delay} seconds')
    await asyncio.sleep(delay)
    print(f'{name} finished after {delay} seconds')
async def main():
    start=time.perf_counter()
    tasks=[asyncio.create_task(do_work(f'task 1',3)),
           asyncio.create_task(do_work(f'task 2',2)),
           asyncio.create_task(do_work(f'task 3',1))]
    await asyncio.gather(*tasks)
    end=time.perf_counter()
    print(f'total time taken for all tasks :{end-start:.2f} seconds')
if __name__=="__main__":
    asyncio.run(main())