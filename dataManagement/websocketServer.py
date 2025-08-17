import asyncio
import websockets

connected = set()

async def listenToData(websocket, path):

    connected.add(websocket)
    try:

        async for message in websocket:

            for conn in connected:
                if conn != websocket:
                    await conn.send(f"{message}")
    finally:

        connected.remove(websocket)

async def main():
    print("Listening for incoming websocket connections...")
    async with websockets.serve(listenToData, "192.168.192.1", 8000):
        await asyncio.Future() 

if __name__ == "__main__":
    asyncio.run(main())
