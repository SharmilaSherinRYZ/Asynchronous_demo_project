#importing necessary libraries
import asyncio
async def customer_waiting_for_order(order_future):
    print('customer is waiting for the order')
    result=await order_future
    print(f'customer got the order! result: {result}')
async def order_delivery(order_future):
    print('delivering the order')
    await asyncio.sleep(2)
    order_future.set_result('order delivered')
    print('order delivered successfully')
async def main():
    order_future=asyncio.Future()
    customer_task=asyncio.create_task(customer_waiting_for_order(order_future))
    delivery_task=asyncio.create_task(order_delivery(order_future))
    await asyncio.gather(customer_task,delivery_task)
if __name__=="__main__":
    asyncio.run(main())