#importing necessary libraries
import requests
import time
url='http://127.0.0.1:8000/delay?time=2'
def sync_requests():
        print(f'starting synchronous request')
        start_time=time.perf_counter()
        for i in range(10):
            req_start=time.perf_counter()
            try:
                response=requests.get(url,timeout=10.0)
                req_end=time.perf_counter()
                print(f'request {i+1} took {req_end-req_start:.2f} seconds')
            except requests.RequestException as e:
                 print(f'an error occurred: {e}')
        end_time=time.perf_counter()
        print(f'total time taken for synchronous requests: {end_time-start_time:.2f} seconds')
if __name__=="__main__":
     sync_requests()



