#Importing all necessary libraries and declaring variables
import os
import threading
import time
import psutil
folder_name="test_folder"
file_nums=50
line_nums=1000

#function for creating folder and adding 50 lines haveing 10000 lines
def create_folder_and_file():
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)
        for file in range(file_nums):
            file_path=os.path.join(folder_name,f'test_file_{file+1}.txt')
            with open(file_path,'w') as f:
                for line_num in range(1,line_nums+1):
                    f.write(f'this is line {line_num} in file{file+1}\n')
        print('files created successfully')
    else:
        print(f'{folder_name} already exists')

#thread worker function to count lines in each file
def count_lines_in_file(file_path,file_name):
    start_time_each=time.perf_counter()
    with open(file_path,'r') as f:
        line_count=sum(1 for _ in f)
    end_time_each=time.perf_counter()
    time_taken_each=end_time_each-start_time_each
    print(f'the file {file_name} has {line_count} number of lines '
          f'toook {time_taken_each:.4f} seconds to count each file')

#main function to create threads and count lines in the file
def count_lines_using_threads():
    threads=[]
    for file_name in os.listdir(folder_name):
        file_path=os.path.join(folder_name,file_name)
        if os.path.isfile(file_path) and file_name.endswith('.txt'):
            t=threading.Thread(target=count_lines_in_file, args=(file_path,file_name))
            threads.append(t)

    #for recording the start time
    start_time=time.perf_counter()

    #start all threads
    for thread in threads:
        thread.start()
    #wait for all threads to complete
    for thread in threads:
        thread.join()
    print(f'total number of threads created: {len(threads)}')
    #record the end time
    end_time=time.perf_counter()
    #record the time taken to count lines
    time_taken=end_time-start_time
    print(f'total time taken to count lines in all files: {time_taken:.4f} seconds')
    print(f'total number of lines counted in all files: {file_nums*line_nums}')

    #Get memory usage for the current process
    process=psutil.Process(os.getpid())
    memory_bytes=process.memory_info().rss
    memory_mb=memory_bytes/(1024**2) #convert bytes to MB
    print(f'memory used by the process: {memory_mb:.4f} MB')

    # Main Script: Create Sample Files and Count Lines with Threads
if __name__=="__main__":
    create_folder_and_file()
    count_lines_using_threads()