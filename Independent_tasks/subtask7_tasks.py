import asyncio
import random
async def download_file(file_id):
    print(f'starting download for file {file_id}')
    delay=random.uniform(1,3)
    await asyncio.sleep(delay)
    print(f'finished downloading for file {file_id} after {delay:.2f} seconds')
async def main():
    tasks=[asyncio.create_task(download_file(i+1)) for i in range(5)]
    await asyncio.gather(*tasks)
if __name__=="__main__":
    asyncio.run(main())