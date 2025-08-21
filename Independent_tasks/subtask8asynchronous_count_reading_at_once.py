#Import necessary libraries
import os
import asyncio
import aiofiles
import time
import psutil

folder_name = "test_folder"
file_nums = 50
line_nums = 1000

# Function to create the folder and sample files (same as original)
def create_folder_and_file():
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)
        for file in range(file_nums):
            file_path = os.path.join(folder_name, f'test_file_{file + 1}.txt')
            with open(file_path, 'w') as f:
                for line_num in range(1, line_nums + 1):
                    f.write(f'this is line {line_num} in file{file + 1}\n')
        print('files created successfully')
    else:
        print(f'{folder_name} already exists')

# Async function to count lines in a single file using aiofiles
async def count_lines_in_file_async(file_path, file_name):
    start_time_each = time.perf_counter()
    async with aiofiles.open(file_path, mode='r') as f:
        content=await f.read()
        line_count=len(content.splitlines())
    end_time_each = time.perf_counter()
    time_taken_each = end_time_each - start_time_each
    print(f'the file {file_name} has {line_count} lines '
          f'took {time_taken_each:.4f} seconds to count each file')

# Main async function to schedule and run file line counting concurrently
async def count_lines_using_asyncio():
    tasks = []
    for file_name in os.listdir(folder_name):
        file_path = os.path.join(folder_name, file_name)
        if os.path.isfile(file_path) and file_name.endswith('.txt'):
            task = asyncio.create_task(count_lines_in_file_async(file_path, file_name))
            tasks.append(task)

    start_time = time.perf_counter()
    await asyncio.gather(*tasks)
    end_time = time.perf_counter()

    total_time = end_time - start_time
    print(f'total number of tasks created: {len(tasks)}')
    print(f'total time taken to count lines in all files: {total_time:.4f} seconds')
    print(f'total number of lines counted in all files: {file_nums * line_nums}')

    # Memory usage
    process = psutil.Process(os.getpid())
    memory_bytes = process.memory_info().rss
    memory_mb = memory_bytes / (1024 ** 2)
    print(f'memory used by the process: {memory_mb:.4f} MB')

# Run the full flow
if __name__ == "__main__":
    create_folder_and_file()
    asyncio.run(count_lines_using_asyncio())