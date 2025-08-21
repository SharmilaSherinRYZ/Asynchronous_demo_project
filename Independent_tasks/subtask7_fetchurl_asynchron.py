#import necessary libraries
import asyncio
import httpx
import time
cities=['London','New York','Tokyo','Paris','Sydney']
url='https://wttr.in/{}?format=j1'
async def fetch_weather_data(client,city,i):
    try:
        response=await client.get(url.format(city),timeout=10.0)
        response.raise_for_status()
        data=response.json()
        temp=data.get('current_condition',[{}])[0].get('temp_C','NA')
        print(f'request {i+1} :current temp in {city} :{temp}°C')
    except Exception as e:
        print(f'an error occured: {e}')
async def fetch_all_weather_data():
    print('starting asynchronous request to fetch weather data')
    start=time.perf_counter()
    async with httpx.AsyncClient() as client:
        tasks=[fetch_weather_data(client,city,i) for i, city in enumerate(cities)]
        await asyncio.gather(*tasks)
    end=time.perf_counter()
    print(f'total time taken for asynchronous requests: {end-start:.2f} seconds')
if __name__=="__main__":
    asyncio.run(fetch_all_weather_data())
