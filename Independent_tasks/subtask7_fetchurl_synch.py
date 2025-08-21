#fetching weather data from a url using synchronous requests
#import necessary libraries
import requests
import time
cities = ["London", "New York", "Tokyo", "Paris", "Sydney"]
url='https://wttr.in/{}?format=j1'
def fetch_synch_weather_data():
    print('starting synchronous request to fetch weather data')
    start=time.perf_counter()
    for i,city in enumerate(cities):
        try:
            response=requests.get(url.format(city),timeout=10.0)
            response.raise_for_status()
            data=response.json()
            temp=data.get('current_condition',[{}])[0].get('temp_C','NA')
            print(f'request {i+1}: current temp in {city}: {temp}°C')
        except Exception as e:
            print(f'an error occured: {e}') 
    end=time.perf_counter()
    print(f'total time taken for synchronous requests: {end-start:.2f} seconds')
if __name__=="__main__":
    fetch_synch_weather_data()