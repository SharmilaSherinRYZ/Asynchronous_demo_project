#importing necessary libraries
import asyncio
import httpx
async def main():
        try:
            async with httpx.AsyncClient() as client:
                  response=await client.get('http://127.0.0.1:8000/delay?time=1',timeout=10.0)
                  response.raise_for_status()
                  print(f'status_code: {response.status_code}')
                  print(f'response json: {response.json()}')
        #for handiling error
        except httpx.RequestError as e:
              print(f'an error occured while requesting: {e}')
        except httpx.HTTPStatusError as e:
              print(f'error response : {e.response.status_code} : {e.response.text}')
        except Exception as e:
              print(f'an unexpected error occured: {e}')
asyncio.run(main())
