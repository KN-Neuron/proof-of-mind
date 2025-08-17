import websocketServer
import dataSender
import dataReceiver
import asyncio
import threading
from time import sleep

def send_data_continuously():
    sleep(5) 
    while True:
        # dataSender.udp_send("192.168.192.1", 7000, "Hello, World!")
        # dataSender.send_data_via_websocket("192.168.192.1", 8000, "Hello, World!")
        print("Sending message")
        sleep(1)  

async def receive_and_forward_udp():
    while True:
        data = await dataReceiver.udp_receive(7000)
        if data:
            #Classifier here

            dataSender.send_data_via_websocket("192.168.192.1", 8000, data)

def run_in_thread():
    threading.Thread(target=send_data_continuously, daemon=True).start()

async def main():
    # run_in_thread()
    print("Starting asyncio listeners")
    await receive_and_forward_udp() 

if __name__ == "__main__":
    asyncio.run(main())